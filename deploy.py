#!/usr/bin/env python3
"""Authorized Netlify deploy. Credentials stay in the environment, never in site files.

No account, domain purchase or paid plan is created. An existing site is required.
Use --prepare for an offline build. Network publication requires --publish.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from zipfile import ZipFile, ZIP_DEFLATED
from build import normalize_https_origin

ROOT = Path(__file__).resolve().parent
API = "https://api.netlify.com/api/v1"


def request_api(path, token, body=None, content_type=None):
    headers = {"Authorization": "Bearer " + token, "User-Agent": "StaticSiteDeployClient/1.0"}
    if content_type: headers["Content-Type"] = content_type
    request = Request(API + path, data=body, headers=headers, method="POST" if body is not None else "GET")
    try:
        with urlopen(request, timeout=90) as response:
            return json.load(response)
    except HTTPError as error:
        # Do not echo a request, token or response that might contain account data.
        raise SystemExit(f"Netlify API returned HTTP {error.code}; no credentials printed") from None


def make_package(output, destination):
    manifest = json.loads((ROOT / "build-manifest.json").read_text())
    if destination.exists():
        with ZipFile(destination) as previous:
            if previous.testzip() is not None:
                raise SystemExit("Existing package is damaged; inspect it before replacing")
    with ZipFile(destination, "w", ZIP_DEFLATED, compresslevel=9) as archive:
        for name in manifest["files"]:
            source = output / name
            assert hashlib.sha256(source.read_bytes()).hexdigest() == manifest["sha256"][name], name
            archive.write(source, name)
    with ZipFile(destination) as archive:
        assert archive.testzip() is None
        assert set(archive.namelist()) == set(manifest["files"])
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare", action="store_true", help="Build a package without publishing")
    parser.add_argument("--publish", action="store_true", help="Explicitly authorize deployment to NETLIFY_SITE_ID")
    parser.add_argument("--base-url", help="Actual authorized HTTPS origin")
    args = parser.parse_args()
    if args.prepare == args.publish:
        raise SystemExit("Choose --prepare (offline) or --publish (external action)")
    site = None
    if args.publish:
        token, site_id = os.environ.get("NETLIFY_AUTH_TOKEN"), os.environ.get("NETLIFY_SITE_ID")
        if not token or not site_id:
            raise SystemExit("Hosting access not configured. Set NETLIFY_AUTH_TOKEN and NETLIFY_SITE_ID outside chat; do not paste secrets into messages.")
        if not re.fullmatch(r"[a-fA-F0-9-]{20,64}", site_id): raise SystemExit("Invalid site identifier")
        site = request_api("/sites/" + site_id, token)
        origin = args.base_url or site.get("ssl_url")
        if not origin: raise SystemExit("The existing Netlify site has no confirmed HTTPS URL")
    else:
        origin = args.base_url
    if origin:
        try:
            origin = normalize_https_origin(origin)
            if site:
                known_origins = set()
                for key in ("ssl_url", "url", "deploy_ssl_url"):
                    value = site.get(key)
                    if value and value.startswith("https://"):
                        known_origins.add(normalize_https_origin(value))
                if origin not in known_origins:
                    raise ValueError("Origin does not belong to the selected Netlify site")
        except ValueError as error:
            raise SystemExit(str(error)) from None
    command = [sys.executable, str(ROOT / "build.py"), "--mode", "production" if origin else "preview"]
    if origin: command.extend(["--base-url", origin])
    subprocess.run(command, cwd=ROOT, check=True)
    subprocess.run([sys.executable, str(ROOT / "verify.py")], cwd=ROOT, check=True)
    package = ROOT / "arsopi-publicacao.zip"
    make_package(ROOT / "public", package)
    print("Package verified:", package.name, package.stat().st_size, "bytes")
    if args.prepare:
        print("Nothing uploaded. Indexation remains disabled unless a real --base-url was supplied.")
        return
    published = request_api("/sites/" + site_id + "/deploys", token, package.read_bytes(), "application/zip")
    deploy_id = published.get("id")
    if not deploy_id: raise SystemExit("No deploy identifier returned; publication not confirmed")
    deadline = time.monotonic() + 240
    state = published
    while state.get("state") not in ("ready", "error", "failed") and time.monotonic() < deadline:
        time.sleep(3)
        state = request_api("/deploys/" + deploy_id, token)
    if state.get("state") != "ready": raise SystemExit("Deploy is not confirmed ready; inspect the provider dashboard")
    current_site = request_api("/sites/" + site_id, token)
    published_id = (current_site.get("published_deploy") or {}).get("id")
    is_published = published_id == deploy_id
    result = {"url": origin, "deploy_id": deploy_id, "state": "published" if is_published else "ready-not-confirmed-published", "previous_published_deploy": (site.get("published_deploy") or {}).get("id")}
    (ROOT / "deployment-result.json").write_text(json.dumps(result, indent=2) + "\n")
    if not is_published:
        raise SystemExit("Deploy processed, but production publication is not confirmed. Inspect publishing locks in the provider dashboard; none was overridden.")
    print("Production deploy confirmed:", origin)
    print("Verify public HTTP responses, HTTPS, headers, navigation, languages and sitemap before claiming completion.")


if __name__ == "__main__":
    main()
