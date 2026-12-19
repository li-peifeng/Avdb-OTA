"""Offline checks for the append-only Gitee mirror."""
import contextlib
import gzip
import hashlib
import io
import json
import os
import unittest
from unittest.mock import patch

import sync_go as mirror


class MirrorTests(unittest.TestCase):
    def setUp(self):
        self.tag = "go-20261218-1540"
        self.anchor = "20261217-1208"
        self.legacy = {"manifest.json": b"original", "avdb-" + self.anchor + ".pkg.enc": b"old"}
        self.destination = self.legacy.copy()
        self.source = {}
        for arch in mirror.ARCHES:
            name = f"avdb-go-linux-{arch}"
            data = arch.encode()
            self.source[name + "-" + self.tag[3:]] = data
            self.source[name + ".json"] = json.dumps({
                "signature": "unit-test", "manifest": {
                    "product": "avdb-go/v1", "os": "linux", "arch": arch, "version": self.tag[3:],
                    "size": len(data), "sha256": hashlib.sha256(data).hexdigest(), "summary": "summary",
                },
            }).encode()
        self.release = {"tag_name": self.tag, "draft": False, "prerelease": True, "assets": [
            {"name": name, "state": "uploaded", "size": len(data),
             "digest": "sha256:" + hashlib.sha256(data).hexdigest()} for name, data in self.source.items()]}
        self.uploaded = []
        self.binaries = [f"avdb-go-linux-{arch}-{self.tag[3:]}" for arch in mirror.ARCHES]
        self.fetched = []

    def api(self, url):
        if url == mirror.GH_API + "?per_page=100":
            return [{"draft": False, "prerelease": False, "tag_name": self.anchor}, self.release]
        if url == mirror.GT_API + "/latest":
            return {"id": 123, "tag_name": self.anchor}
        self.assertEqual(url, mirror.GT_API + "/123/attach_files")
        return [{"name": name} for name in self.destination]

    def fetch(self, url, path, limit):
        files = self.source if url.startswith(mirror.GITHUB + "/") else self.destination
        name = url.split("/")[-1]
        self.fetched.append(name)
        data = files[name]
        if name.endswith(".gz"):
            self.assertEqual(limit, mirror.GITEE_LIMIT - 1)
        self.assertLessEqual(len(data), limit)
        path.write_bytes(data)

    def upload(self, endpoint, path, name):
        self.assertEqual(endpoint, mirror.GT_API + "/123/attach_files")
        self.assertNotIn(name, self.destination)
        self.destination[name] = path.read_bytes()
        self.uploaded.append(name)

    def run_mirror(self, tag):
        with patch.dict(os.environ, {"GITEE_REPOSITORY_URL": mirror.GITEE, "EVENT_GO_TAG": tag}), \
                patch.object(mirror, "api", self.api), patch.object(mirror, "fetch", self.fetch), \
                patch.object(mirror.time, "sleep"), \
                patch.object(mirror, "upload", self.upload), contextlib.redirect_stdout(io.StringIO()):
            mirror.main()

    def test_upload_and_retry_never_touch_original_files(self):
        self.run_mirror(self.tag)
        self.run_mirror("")
        self.assertEqual(self.uploaded, [n + ".gz" for n in self.binaries] +
                         [n + ".json" for n in self.binaries])
        for arch, name in zip(mirror.ARCHES, self.binaries):
            packed = self.destination[name + ".gz"]
            self.assertEqual(gzip.decompress(packed), self.source[name])
            self.assertEqual(packed[4:8], bytes(4))
            self.assertEqual(self.destination[name + ".json"], self.source[f"avdb-go-linux-{arch}.json"])
        self.assertTrue(self.legacy.items() <= self.destination.items())

    def test_deterministic_gzip_and_partial_retry(self):
        self.run_mirror(self.tag)
        first = self.destination.copy()
        self.destination = self.legacy.copy()
        self.run_mirror(self.tag)
        self.assertEqual(self.destination, first)
        self.uploaded.clear()
        del self.destination[self.binaries[1] + ".json"]
        name = self.binaries[0]
        # A previous runner might have compressed identical signed bytes differently.
        packed = gzip.compress(self.source[name], mtime=1)
        self.destination[name + ".gz"] = packed
        self.destination[name] = self.source[name]
        self.run_mirror(self.tag)
        self.assertEqual(self.uploaded, [self.binaries[1] + ".json"])
        self.assertEqual(self.destination[name + ".gz"], packed)
        self.assertEqual(self.destination[name], self.source[name])

    def test_complete_uncompressed_release_is_verified_without_changes(self):
        for arch, name in zip(mirror.ARCHES, self.binaries):
            self.destination[name] = self.source[name]
            self.destination[name + ".json"] = self.source[f"avdb-go-linux-{arch}.json"]
        before = self.destination.copy()
        self.run_mirror(self.tag)
        self.assertFalse(self.uploaded)
        self.assertEqual(self.destination, before)
        self.assertCountEqual(self.fetched[4:], set(before) - set(self.legacy))
        self.destination[self.binaries[0]] = b"wrong"
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.run_mirror(self.tag)
        self.assertFalse(self.uploaded)

    def test_refuse_damaged_or_oversized_download_without_replacing(self):
        name = self.binaries[0]
        packed = gzip.compress(self.source[name])
        for bad, why in [
            (gzip.compress(b"wrong"), "SHA-256"),
            (gzip.compress(b"tiny"), "size"),
            (packed[:-1], "Invalid gzip"),
            (packed + gzip.compress(b"more"), "exceeds"),
            (gzip.compress(bytes(2 << 20)), "exceeds"),
        ]:
            with self.subTest(reason=why):
                self.destination[name + ".gz"] = bad
                with self.assertRaisesRegex(ValueError, why):
                    self.run_mirror(self.tag)
                self.assertEqual(self.destination[name + ".gz"], bad)
                self.assertFalse(self.uploaded)

    def test_check_archive_limit_before_upload(self):
        with patch.object(mirror, "GITEE_LIMIT", 25), self.assertRaisesRegex(ValueError, "compressed size"):
            self.run_mirror(self.tag)
        self.assertFalse(self.uploaded)
        self.assertEqual(self.destination, self.legacy)

    def test_reject_github_mismatch_before_compression(self):
        with patch.object(mirror, "compress") as compress:
            self.source[self.binaries[0]] = b"wrong"
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                self.run_mirror(self.tag)
            self.source[self.binaries[0]] = b"amd64"
            index = "avdb-go-linux-arm64.json"
            self.source[index] = self.source[index].replace(b"arm64", b"amd64")
            asset = next(a for a in self.release["assets"] if a["name"] == index)
            asset["digest"] = "sha256:" + hashlib.sha256(self.source[index]).hexdigest()
            with self.assertRaisesRegex(ValueError, "disagree"):
                self.run_mirror(self.tag)
            compress.assert_not_called()
        self.assertFalse(self.uploaded)

    def test_wrong_tag_and_partial_releases_are_rejected(self):
        with self.assertRaises(ValueError):
            self.run_mirror("go-" + self.anchor)
        self.release["assets"].pop()
        with self.assertRaises(ValueError):
            self.run_mirror(self.tag)
        self.assertEqual(self.destination, self.legacy)

    def test_missing_python_files_reject_upload(self):
        del self.destination["manifest.json"]
        with self.assertRaises(ValueError):
            self.run_mirror(self.tag)
        self.assertFalse(self.uploaded)


if __name__ == "__main__":
    unittest.main()
