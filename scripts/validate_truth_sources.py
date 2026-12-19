#!/usr/bin/env python3
"""Zero-dependency validator for Telegraph truth_source YAML descriptors."""
import argparse
import ipaddress
import pathlib
import re
import sys
import urllib.parse
import urllib.request

FORBIDDEN_HOSTS = {'localhost', 'metadata.google.internal', '169.254.169.254'}
FORBIDDEN_SUFFIXES = ('.local', '.internal', '.localhost')


def extract_field(text: str, key: str) -> str | None:
    m = re.search(rf'^{re.escape(key)}:\s*(.+?)\s*$', text, re.M)
    return m.group(1).strip().strip("'\"") if m else None


def validate_url(url: str) -> list[str]:
    errs = []
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != 'https':
        errs.append(f'URL must be https://, got {url}')
    if parsed.username or parsed.password:
        errs.append(f'URL must not contain credentials: {url}')
    host = (parsed.hostname or '').lower()
    if not host:
        errs.append(f'URL missing hostname: {url}')
        return errs
    if host in FORBIDDEN_HOSTS or host.endswith(FORBIDDEN_SUFFIXES):
        errs.append(f'Forbidden host: {host}')
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            errs.append(f'Non-public IP forbidden: {host}')
    except ValueError:
        pass
    return errs


def validate_file(path: pathlib.Path) -> list[str]:
    errs = []
    raw = path.read_bytes()
    if len(raw) > 32 * 1024:
        errs.append(f'{path.name}: exceeds 32 KiB limit ({len(raw)} bytes)')
    text = raw.decode('utf-8')
    if '\x00' in text:
        errs.append(f'{path.name}: contains NUL byte')
    for req in ('version', 'kind', 'slug', 'base_url', 'name'):
        if not extract_field(text, req):
            errs.append(f'{path.name}: missing required field {req}')
    if extract_field(text, 'kind') != 'miner':
        errs.append(f'{path.name}: kind must be miner')
    if not re.search(r'^auth:\s*\n\s+type:\s*none\s*$', text, re.M):
        errs.append(f'{path.name}: auth.type must be none')
    base_url = extract_field(text, 'base_url')
    if base_url:
        errs.extend(f'{path.name}: {e}' for e in validate_url(base_url))
    if not re.search(r'^\s+external_path:\s*/', text, re.M):
        errs.append(f'{path.name}: external_path must start with /')
    if '@latest' in text:
        errs.append(f'{path.name}: avoid mutable @latest CDN tags rejected by devnode')
    return errs


def probe_url(url: str) -> int:
    req = urllib.request.Request(url, headers={'User-Agent': 'driftwork-eval-pool/1.0'})
    with urllib.request.urlopen(req, timeout=12) as resp:
        return resp.status


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default='truth_sources')
    ap.add_argument('--live-probe', action='store_true')
    args = ap.parse_args()
    root = pathlib.Path(args.dir)
    files = sorted(root.glob('*.yaml'))
    if not files:
        print('No YAML files found', file=sys.stderr)
        return 1
    failed = 0
    for f in files:
        errs = validate_file(f)
        if errs:
            failed += 1
            for e in errs:
                print('FAIL:', e, file=sys.stderr)
        else:
            print(f'OK: {f.name} ({f.stat().st_size} bytes)')
            if args.live_probe:
                base = extract_field(f.read_text(), 'base_url')
                ext = re.search(r'external_path:\s*(/\S+)', f.read_text())
                if base and ext and '{' not in ext.group(1):
                    try:
                        code = probe_url(base + ext.group(1))
                        print(f'  LIVE HTTP {code}: {base + ext.group(1)}')
                    except Exception as exc:
                        print(f'  LIVE WARN: {base + ext.group(1)} -> {exc}')
    print(f'Validated {len(files)} truth_source descriptors ({failed} failed).')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
