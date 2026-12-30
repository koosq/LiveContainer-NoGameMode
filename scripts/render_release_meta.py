#!/usr/bin/env python3
"""为 GitHub Release 渲染校验清单、SideStore 更新源与发布说明。

用法: render_release_meta.py --dist <补丁IPA目录> --packaging <模板目录> --out <输出目录> --tag <tag>
"""
import argparse
import hashlib
import os

NAME_6 = "LiveContainer-SideStore-3.8.18.6-Ultimate-NoGameMode.ipa"
NAME_4 = "LiveContainer-SideStore-3.8.18.4-Ultimate-NoGameMode.ipa"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", required=True)
    ap.add_argument("--packaging", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="v3.8.18.6-nogamemode")
    args = ap.parse_args()

    p6 = os.path.join(args.dist, NAME_6)
    p4 = os.path.join(args.dist, NAME_4)
    for p in (p6, p4):
        if not os.path.isfile(p):
            raise SystemExit("missing built ipa: " + p)

    tokens = {
        "TAG": args.tag,
        "SHA256_6": sha256(p6),
        "SIZE_6": str(os.path.getsize(p6)),
        "SHA256_4": sha256(p4),
        "SIZE_4": str(os.path.getsize(p4)),
        "UPSTREAM_SHA_6": "f19342a1b3ab70281e8c0a04e6ade0de80408228d9e4caa8139d975a67cbbf53",
        "UPSTREAM_SHA_4": "64dd1e1c0b24b538efeafddf9bb8efd148aa1abf8fddf5f0e433a0519f4f5bb6",
    }

    def render(text):
        for k, v in tokens.items():
            text = text.replace("{{" + k + "}}", v)
        if "{{" in text:
            raise SystemExit("unresolved placeholder in template")
        return text

    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.packaging, "nogamemode.json.in"), encoding="utf-8") as f:
        json_text = render(f.read())
    with open(os.path.join(args.out, "nogamemode.json"), "w", encoding="utf-8") as f:
        f.write(json_text)
    with open(os.path.join(args.packaging, "RELEASE_NOTES.md.in"), encoding="utf-8") as f:
        notes = render(f.read())
    with open(os.path.join(args.out, "RELEASE_NOTES.md"), "w", encoding="utf-8") as f:
        f.write(notes)
    with open(os.path.join(args.out, "SHA256SUMS.txt"), "w", encoding="utf-8") as f:
        f.write("%s  %s\n%s  %s\n" % (tokens["SHA256_6"], NAME_6, tokens["SHA256_4"], NAME_4))
    print("metadata rendered to", args.out)


if __name__ == "__main__":
    main()
