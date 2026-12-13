#!/usr/bin/env python3
"""The asset library: make a heavy asset once, reuse it in every video.

3D character clips, room plates, voice takes, avatar talking poses and cut screen recordings
are slow or cost credits to make. Each one is saved under a key made from everything that
decides how it looks or sounds (the inputs), so the next video finds it instead of making it again.

    asset_lib.py init  LIB
    asset_lib.py key   KIND k=v ... [--file PATH ...]          print the key for these inputs
    asset_lib.py get   LIB KIND k=v ... [--file PATH ...]      print the saved path (exit 0), or the key (exit 3)
    asset_lib.py put   LIB KIND NAME SRC [SRC ...] -- k=v ... [--file PATH ...] [--cost SECONDS] [--credits N]
    asset_lib.py list  LIB [KIND]
    asset_lib.py plan  LIB needs.json                          what a video can reuse, what it must make, and the time
    asset_lib.py stats LIB                                     time and credits the library has saved

KIND is a folder name: mascot-clip, plate, voice, avatar-talk, capture, sfx, music, still.
k=v are the inputs (voice=candy model=v4 text="Okay. One more reel."). --file adds a file's
content to the key (a .blend, a pose sheet, a recording), so a changed source makes a new key.
LIB is a folder on the computer that keeps the product's media (never /tmp: it is wiped).

needs.json for `plan`: {"assets": [{"kind": "mascot-clip", "params": {...}, "files": [...],
"make_seconds": 300, "credits": 0, "what": "wide, phone, 2 s"}]}
"""
import hashlib, json, os, shutil, subprocess, sys, time
from pathlib import Path

VERSION = 1


def file_digest(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def make_key(kind, params, files=()):
    h = hashlib.sha1()
    h.update(f"v{VERSION}|{kind}|".encode())
    for k in sorted(params):
        h.update(f"{k}={params[k]}\n".encode())
    for f in sorted(files):
        h.update(f"file:{file_digest(f)}\n".encode())
    return h.hexdigest()[:12]


def parse(args):
    """k=v pairs, --file PATH, --cost S, --credits N."""
    params, files, extra = {}, [], {}
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--file":
            files.append(args[i + 1]); i += 2; continue
        if a in ("--cost", "--credits"):
            extra[a[2:]] = float(args[i + 1]); i += 2; continue
        if "=" not in a:
            sys.exit(f"not an input: {a!r} (use k=v)")
        k, v = a.split("=", 1)
        params[k] = v; i += 1
    for f in files:
        if not os.path.isfile(f):
            sys.exit(f"no such file: {f}")
    return params, files, extra


def manifest_path(lib):
    return Path(lib) / "library.json"


def load(lib):
    p = manifest_path(lib)
    if not p.exists():
        sys.exit(f"no library at {lib} (run: asset_lib.py init {lib})")
    return json.loads(p.read_text())


def save(lib, m):
    p = manifest_path(lib)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(m, indent=1, sort_keys=True))
    os.replace(tmp, p)


def clone(src, dst):
    """Copy, using an APFS clone on macOS (no extra disk) when it can."""
    src, dst = Path(src), Path(dst)
    if sys.platform == "darwin":
        r = subprocess.run(["cp", "-cR" if src.is_dir() else "-c", str(src), str(dst)], capture_output=True)
        if r.returncode == 0:
            return
    if src.is_dir():
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)


def size_of(p):
    p = Path(p)
    if p.is_file():
        return p.stat().st_size
    return sum(f.stat().st_size for f in p.rglob("*") if f.is_file())


def lookup(lib, key):
    m = load(lib)
    e = m["assets"].get(key)
    if e and (Path(lib) / e["path"]).exists():
        return e
    return None


def cmd_init(lib):
    Path(lib).mkdir(parents=True, exist_ok=True)
    if not manifest_path(lib).exists():
        save(lib, {"version": VERSION, "assets": {}, "reuses": []})
    print(f"library ready: {lib}")


def cmd_get(lib, kind, args):
    params, files, _ = parse(args)
    key = make_key(kind, params, files)
    e = lookup(lib, key)
    if not e:
        print(key)
        sys.exit(3)
    m = load(lib)
    m["reuses"].append({"key": key, "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                        "saved_seconds": e.get("cost", 0), "saved_credits": e.get("credits", 0)})
    save(lib, m)
    print(Path(lib) / e["path"])


def cmd_put(lib, kind, name, rest):
    if "--" not in rest:
        sys.exit("put: give the source files, then --, then the inputs")
    cut = rest.index("--")
    srcs, args = rest[:cut], rest[cut + 1:]
    params, files, extra = parse(args)
    for s in srcs:
        if not os.path.exists(s):
            sys.exit(f"no such source: {s}")
    key = make_key(kind, params, files)
    safe = "".join(c if c.isalnum() or c in "-_." else "-" for c in name)[:60]
    rel = Path(kind) / f"{safe}__{key}"
    dst = Path(lib) / rel
    m = load(lib)
    if dst.exists():
        shutil.rmtree(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    if len(srcs) == 1 and os.path.isdir(srcs[0]):
        clone(srcs[0], dst)                      # a folder (frames, poses) becomes the asset itself
    else:
        dst.mkdir()
        for s in srcs:
            clone(s, dst / Path(s).name)
    m["assets"][key] = {"kind": kind, "name": name, "path": str(rel), "params": params,
                        "files": [os.path.basename(f) for f in files], "bytes": size_of(dst),
                        "cost": extra.get("cost", 0), "credits": extra.get("credits", 0),
                        "made": time.strftime("%Y-%m-%dT%H:%M:%S")}
    save(lib, m)
    print(dst)


def cmd_list(lib, kind=None):
    m = load(lib)
    rows = [e for e in m["assets"].values() if not kind or e["kind"] == kind]
    for e in sorted(rows, key=lambda e: (e["kind"], e["name"])):
        print(f"{e['kind']:<12} {e['name']:<34} {e['bytes'] / 1e6:7.1f} MB  {e['path']}")
    print(f"{len(rows)} assets")


def cmd_plan(lib, needs_file):
    needs = json.loads(Path(needs_file).read_text())["assets"]
    have, make = [], []
    for n in needs:
        files = n.get("files", [])
        key = make_key(n["kind"], {k: str(v) for k, v in n.get("params", {}).items()}, files)
        (have if lookup(lib, key) else make).append((n, key))
    secs = sum(n.get("make_seconds", 0) for n, _ in make)
    creds = sum(n.get("credits", 0) for n, _ in make)
    saved = sum(n.get("make_seconds", 0) for n, _ in have)
    print(f"reuse {len(have)}, make {len(make)}")
    for n, k in have:
        print(f"  reuse  {n['kind']:<12} {n.get('what', k)}")
    for n, k in make:
        print(f"  MAKE   {n['kind']:<12} {n.get('what', k)}  ~{n.get('make_seconds', 0) / 60:.1f} min"
              + (f", {n['credits']} credits" if n.get("credits") else ""))
    print(f"time to make the missing assets: ~{secs / 60:.1f} min; credits: {creds:g}; "
          f"time saved by reuse: ~{saved / 60:.1f} min")


def cmd_stats(lib):
    m = load(lib)
    s = sum(r["saved_seconds"] for r in m["reuses"])
    c = sum(r["saved_credits"] for r in m["reuses"])
    b = sum(e["bytes"] for e in m["assets"].values())
    print(f"{len(m['assets'])} assets, {b / 1e6:.1f} MB; {len(m['reuses'])} reuses saved "
          f"~{s / 60:.1f} min and {c:g} credits")


def main(a):
    if len(a) < 2:
        sys.exit(__doc__)
    c = a[1]
    if c == "init" and len(a) == 3:
        return cmd_init(a[2])
    if c == "key" and len(a) >= 3:
        p, f, _ = parse(a[3:])
        return print(make_key(a[2], p, f))
    if c == "get" and len(a) >= 4:
        return cmd_get(a[2], a[3], a[4:])
    if c == "put" and len(a) >= 6:
        return cmd_put(a[2], a[3], a[4], a[5:])
    if c == "list" and len(a) in (3, 4):
        return cmd_list(a[2], a[3] if len(a) == 4 else None)
    if c == "plan" and len(a) == 4:
        return cmd_plan(a[2], a[3])
    if c == "stats" and len(a) == 3:
        return cmd_stats(a[2])
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
