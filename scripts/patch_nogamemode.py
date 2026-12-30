#!/usr/bin/env python3
"""关闭 LiveContainer-Ultimate IPA 默认开启的系统游戏模式（跨平台版，供 CI 使用）。

用法: python3 patch_nogamemode.py 输入.ipa 输出.ipa

与 macOS 版 patch_nogamemode.sh 做完全相同的修改：
  * Payload/LiveContainer.app/Info.plist
      GCSupportsGameMode / LSSupportsGameMode -> False
      LSApplicationCategoryType -> public.app-category.education
  * Payload/LiveContainer.app/PlugIns/LiveProcess.appex/Info.plist
      GCSupportsGameMode / LSSupportsGameMode -> False
  * 删除上述两个 bundle 的旧 _CodeSignature（Info.plist 变更后原签名清单失效，
    由 SideStore / AltStore 安装时用用户自己的证书重签重建）。

不修改任何可执行文件、框架或资源。
许可证: AGPL-3.0（与本仓库及上游 LiveContainer-Ultimate 一致）。
"""
import hashlib
import os
import plistlib
import shutil
import sys
import tempfile
import zipfile

MAIN_PLIST = "Payload/LiveContainer.app/Info.plist"
PROC_PLIST = "Payload/LiveContainer.app/PlugIns/LiveProcess.appex/Info.plist"
STALE_SIGNATURES = [
    "Payload/LiveContainer.app/_CodeSignature",
    "Payload/LiveContainer.app/PlugIns/LiveProcess.appex/_CodeSignature",
]


def patch_plist(path, is_main):
    with open(path, "rb") as f:
        data = plistlib.load(f)
    data["GCSupportsGameMode"] = False
    data["LSSupportsGameMode"] = False
    if is_main:
        data["LSApplicationCategoryType"] = "public.app-category.education"
    with open(path, "wb") as f:
        plistlib.dump(data, f, fmt=plistlib.FMT_XML, sort_keys=False)


def verify_plist(path, is_main):
    with open(path, "rb") as f:
        data = plistlib.load(f)
    assert data["GCSupportsGameMode"] is False, path
    assert data["LSSupportsGameMode"] is False, path
    if is_main:
        assert data["LSApplicationCategoryType"] == "public.app-category.education", path


def extract(ipa, dest):
    with zipfile.ZipFile(ipa) as z:
        for info in z.infolist():
            name = info.filename
            if name.startswith("/") or ".." in name.split("/"):
                raise SystemExit("unsafe path in ipa: " + name)
            z.extract(info, dest)
            mode = (info.external_attr >> 16) & 0o7777
            target = os.path.join(dest, name)
            if mode and not info.is_dir() and os.path.exists(target):
                os.chmod(target, mode)


def repack(stage, out):
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(stage):
            dirs.sort()
            for fn in sorted(files):
                full = os.path.join(root, fn)
                arc = os.path.relpath(full, stage).replace(os.sep, "/")
                info = zipfile.ZipInfo.from_file(full, arc)
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(full, "rb") as fp:
                    z.writestr(info, fp.read())


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    src, dst = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    with tempfile.TemporaryDirectory() as tmp:
        extract(src, tmp)
        main_plist = os.path.join(tmp, MAIN_PLIST)
        proc_plist = os.path.join(tmp, PROC_PLIST)
        for p in (main_plist, proc_plist):
            if not os.path.isfile(p):
                raise SystemExit("missing expected plist: " + p)
        patch_plist(main_plist, True)
        patch_plist(proc_plist, False)
        verify_plist(main_plist, True)
        verify_plist(proc_plist, False)
        for rel in STALE_SIGNATURES:
            shutil.rmtree(os.path.join(tmp, rel), ignore_errors=True)
        repack(tmp, dst)
    digest = hashlib.sha256()
    with open(dst, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    print("patched -> %s" % dst)
    print("%s  %s" % (digest.hexdigest(), os.path.basename(dst)))


if __name__ == "__main__":
    main()
