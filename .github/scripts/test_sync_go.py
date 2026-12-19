"""Offline checks for the append-only Gitee mirror."""
import contextlib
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

    def api(self, url):
        if url == mirror.GH_API + "?per_page=100":
            return [{"draft": False, "prerelease": False, "tag_name": self.anchor}, self.release]
        if url == mirror.GT_API + "/latest":
            return {"id": 123, "tag_name": self.anchor}
        self.assertEqual(url, mirror.GT_API + "/123/attach_files")
        return [{"name": name} for name in self.destination]

    def download(self, url, path, asset):
        files = self.source if url.startswith(mirror.GITHUB + "/") else self.destination
        data = files[url.split("/")[-1]]
        self.assertEqual(asset["digest"], "sha256:" + hashlib.sha256(data).hexdigest())
        path.write_bytes(data)

    def upload(self, endpoint, path, name):
        self.assertEqual(endpoint, mirror.GT_API + "/123/attach_files")
        self.assertNotIn(name, self.destination)
        self.destination[name] = path.read_bytes()
        self.uploaded.append(name)

    def run_mirror(self, tag):
        with patch.dict(os.environ, {"GITEE_REPOSITORY_URL": mirror.GITEE, "EVENT_GO_TAG": tag}), \
                patch.object(mirror, "api", self.api), patch.object(mirror, "download", self.download), \
                patch.object(mirror, "upload", self.upload), contextlib.redirect_stdout(io.StringIO()):
            mirror.main()

    def test_upload_and_retry_never_touch_original_files(self):
        self.run_mirror(self.tag)
        self.run_mirror("")
        self.assertEqual(len(self.uploaded), 4)
        self.assertTrue(all(name.startswith("avdb-go-linux-") for name in self.uploaded))
        self.assertTrue(all(name.endswith(self.tag[3:]) for name in self.uploaded[:2]))
        self.assertTrue(all(name.endswith(self.tag[3:] + ".json") for name in self.uploaded[2:]))
        self.assertTrue(self.legacy.items() <= self.destination.items())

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
