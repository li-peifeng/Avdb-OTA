"""Append signed Go files to an existing Python release. Never create or edit a release."""
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from urllib import request

GITHUB = "https://github.com/li-peifeng/Avdb-OTA"
GITEE = "https://gitee.com/avdb/ota"
GH_API = "https://api.github.com/repos/li-peifeng/Avdb-OTA/releases"
GT_API = "https://gitee.com/api/v5/repos/avdb/ota/releases"
ARCHES = ("amd64", "arm64")
VERSION = r"[0-9]{8}-[0-9]{4}"
MAX = 256 << 20


def require(condition, message):
    if not condition:
        raise ValueError(message)


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def api(url):
    # Authenticated requests are limited to metadata on the two fixed APIs.
    env = "GH_TOKEN" if url.startswith(GH_API) else "GITEE_TOKEN"
    req = request.Request(url, headers={"Authorization": "Bearer " + os.environ[env],
                                       "Accept": "application/json", "User-Agent": "avdb-go-ota"})
    with request.build_opener(NoRedirect).open(req, timeout=30) as f:
        return json.load(f)


def source(tag):
    releases = [r for r in api(GH_API + "?per_page=100") if not r["draft"] and r["prerelease"]
                and re.fullmatch("go-" + VERSION, r["tag_name"])]
    if not tag and not releases:
        return None
    require(releases, "Go prerelease not found")
    latest = max(releases, key=lambda r: r["tag_name"])
    require(not tag or tag == latest["tag_name"], "Only the latest published Go prerelease can be mirrored")
    datetime.strptime(latest["tag_name"], "go-%Y%m%d-%H%M")
    return latest


def destination():
    release = api(GT_API + "/latest")
    anchor = release["tag_name"]
    require(re.fullmatch(VERSION, anchor) and not release.get("prerelease"), "Invalid Gitee Python release")
    endpoint = GT_API + "/" + str(int(release["id"])) + "/attach_files"
    names = [entry["name"] for entry in api(endpoint)]
    require(names.count("manifest.json") == 1 and names.count(f"avdb-{anchor}.pkg.enc") == 1,
            "Incomplete Gitee Python release, refusing to upload")
    return anchor, endpoint, names


def download(url, path, asset):
    # Public attachment downloads run without any API credentials or curl config.
    size = int(asset["size"])
    limit = (64 << 10) if path.suffix == ".json" else MAX
    require(0 < size <= limit, "Invalid release file size")
    subprocess.run(["curl", "-q", "--fail", "--silent", "--location", "--max-redirs", "3",
                    "--proto", "=https", "--proto-redir", "=https", "--max-time", "600",
                    "--max-filesize", str(limit), "--retry", "2", "--output", path, url],
                   check=True, env={"PATH": os.environ["PATH"]})
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    require(path.stat().st_size == size and asset["digest"] == "sha256:" + digest,
            f"Size or SHA-256 mismatch for {path.name}")


def upload(endpoint, path, name):
    token = os.environ["GITEE_TOKEN"]
    require(re.fullmatch(r"[a-zA-Z0-9._~+/-]+=*", token), "Invalid Gitee token")
    # Keep secrets out of the command line and never follow an upload redirect.
    status = subprocess.run(["curl", "-q", "--silent", "--config", "-", "--max-time", "600",
                             "--output", "/dev/null", "--write-out", "%{http_code}",
                             "--form", f"file=@{path};filename={name}", endpoint],
                            input=f'header = "Authorization: Bearer {token}"\n', text=True,
                            stdout=subprocess.PIPE, check=True, env={"PATH": os.environ["PATH"]})
    require(status.stdout in ("200", "201"), f"Gitee upload failed HTTP {status.stdout}")


def stage(release, folder):
    tag = release["tag_name"]
    version = tag[3:]
    assets = {a["name"]: a for a in release["assets"]}
    binaries = [f"avdb-go-linux-{arch}-{version}" for arch in ARCHES]
    manifests = [f"avdb-go-linux-{arch}.json" for arch in ARCHES]
    require(len(release["assets"]) == 4 and set(assets) == set(binaries + manifests),
            "Expected exactly two Linux binaries and two signed manifests")
    files = {}
    for original, dest in zip(binaries + manifests, binaries + [n + ".json" for n in binaries]):
        asset = assets[original]
        require(asset.get("state") == "uploaded", "Incomplete GitHub upload")
        download(f"{GITHUB}/releases/download/{tag}/{original}", folder / dest, asset)
        files[dest] = asset
    summaries = set()
    for arch, name in zip(ARCHES, binaries):
        envelope = json.loads((folder / (name + ".json")).read_bytes())
        m = envelope["manifest"]
        require(envelope["signature"] and m["version"] == version and m["product"] == "avdb-go/v1"
                and m["os"] == "linux" and m["arch"] == arch and m["size"] == files[name]["size"]
                and "sha256:" + m["sha256"] == files[name]["digest"], "Go manifest and binary disagree")
        summaries.add(m["summary"])
    require(len(summaries) == 1, "Go summaries differ")
    return files


def main():
    configured = os.environ["GITEE_REPOSITORY_URL"].rstrip("/").removesuffix(".git")
    require(configured == GITEE, "GITEE_REPOSITORY_URL does not match the public Avdb OTA mirror")
    release = source(os.environ.get("EVENT_GO_TAG", ""))
    if release is None:
        print("No Go release to mirror yet")
        return
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        files = stage(release, folder)
        anchor, endpoint, existing = destination()
        # Copy binaries first. Retrying never replaces or deletes an existing
        # attachment, even if a same-name attachment has the wrong digest.
        for name, asset in files.items():
            require(existing.count(name) <= 1, "Duplicate Gitee attachment")
            if name not in existing:
                upload(endpoint, folder / name, name)
            for attempt in range(3):
                try:
                    download(f"{GITEE}/releases/download/{anchor}/{name}", folder / name, asset)
                    break
                except (ValueError, subprocess.SubprocessError):
                    if attempt == 2:
                        raise
                    time.sleep(5)
        current, _, final = destination()
        require(current == anchor and all(final.count(n) == 1 for n in files),
                "Gitee latest changed or attachments are incomplete, retry the workflow")
        print(f"Verified both architectures and manifests for {release['tag_name']} on Gitee {anchor}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, TypeError, subprocess.SubprocessError):
        sys.exit("Go mirror failed. Check releases, repository access and connectivity, then retry.")
    except ValueError as exc:
        sys.exit(f"Go mirror failed: {exc}")
