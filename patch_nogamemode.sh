#!/bin/bash
# 关闭 LiveContainer-Ultimate IPA 默认开启的「系统游戏模式」
# 用法: ./patch_nogamemode.sh 输入.ipa 输出.ipa
# 原理: Ultimate 作者在 Info.plist 里写入 LSSupportsGameMode/GCSupportsGameMode=true
#       且 LSApplicationCategoryType=public.app-category.games，iOS 因此把 LC 当游戏，
#       一打开就自动进入游戏模式。本脚本将两者改回 false、分类改回 upstream 的 education。
# 注意: 修改后必须经 SideStore/AltStore 重新签名安装（不能直接覆盖已装应用）。
set -euo pipefail
IN="$1"; OUT="$2"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
unzip -q "$IN" -d "$TMP"
for plist in "$TMP/Payload/LiveContainer.app/Info.plist" \
             "$TMP/Payload/LiveContainer.app/PlugIns/LiveProcess.appex/Info.plist"; do
  [ -f "$plist" ] || { echo "missing: $plist" >&2; exit 1; }
  /usr/bin/plutil -replace GCSupportsGameMode -bool NO "$plist"
  /usr/bin/plutil -replace LSSupportsGameMode -bool NO "$plist"
done
/usr/bin/plutil -replace LSApplicationCategoryType -string public.app-category.education \
  "$TMP/Payload/LiveContainer.app/Info.plist"
# 被改过 plist 的 bundle 旧签名失效，删除旧 _CodeSignature，由 SideStore 重签时重建
rm -rf "$TMP/Payload/LiveContainer.app/_CodeSignature" \
       "$TMP/Payload/LiveContainer.app/PlugIns/LiveProcess.appex/_CodeSignature"
( cd "$TMP" && zip -qry "$OUT" Payload )
echo "patched -> $OUT"
shasum -a 256 "$OUT"
