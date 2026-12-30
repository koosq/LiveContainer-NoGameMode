# NOTICE — 修改声明、对应源码与第三方许可

## 1. 修改声明（AGPL-3.0 §5(a)）

本仓库发布的下列二进制文件是 **[LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate)**（作者 [@123huaiyy](https://github.com/123huaiyy)，许可证 AGPL-3.0）的**修改版**：

- `LiveContainer-SideStore-3.8.18.6-Ultimate-NoGameMode.ipa`（基于上游 tag `v3.8.18.6-ultimate` 的纯净版资产）
- `LiveContainer-SideStore-3.8.18.4-Ultimate-NoGameMode.ipa`（基于上游 tag `v3.8.18.4-ultimate` 的纯净版资产）

修改者：GitHub [@koosq](https://github.com/koosq)　修改日期：**2026-12-30**

修改内容（全部）：

1. `Payload/LiveContainer.app/Info.plist`：
   - `GCSupportsGameMode`：`true` → `false`
   - `LSSupportsGameMode`：`true` → `false`
   - `LSApplicationCategoryType`：`public.app-category.games` → `public.app-category.education`
2. `Payload/LiveContainer.app/PlugIns/LiveProcess.appex/Info.plist`：
   - `GCSupportsGameMode`：`true` → `false`
   - `LSSupportsGameMode`：`true` → `false`
3. 删除上述两个 bundle 的旧 `_CodeSignature/CodeResources`（原 ad-hoc 签名清单因 plist 变更而失效，由安装时的签名工具重建）。

未修改任何可执行文件、框架、动态库、资源或代码逻辑；未包含 ThemeMod 主题组件。逐文件 SHA-256 比对结果见 README 第 2 节。

## 2. 对应源码（AGPL-3.0 §6）

上述修改版对应的完整源码 = 以下两项的组合，任何人可用以重建等价产物：

1. **上游源码**：[https://github.com/123huaiyy/LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate)
   - 发布元数据（GitHub Releases API）记录的 `target_commitish`：`32018419d1af1431b39518f6201b9d00e56f23e3`
   - 对应 tag：`v3.8.18.4-ultimate`、`v3.8.18.6-ultimate`
   - 重建方式：修改 `LiveContainer/LiveContainer/Info.plist` 与 `LiveContainer/LiveProcess/Info.plist` 为上述取值后，运行上游仓库的 GitHub Actions 工作流 *Build LiveContainer 3.8.18 Ultimate*。
2. **本仓库的修改脚本**：[`patch_nogamemode.sh`](patch_nogamemode.sh)
   - 直接对上游官方 IPA 应用本脚本即可得到本仓库发布的补丁包（重新压缩导致的字节级差异不影响内容等价）。

本仓库自身（脚本与文档）同样以 **AGPL-3.0** 发布，完整许可证文本见 [`LICENSE`](LICENSE)。

## 3. 许可证

- 上游 LiveContainer：AGPL-3.0 — <https://github.com/LiveContainer/LiveContainer>
- 上游 LiveContainer-Ultimate：AGPL-3.0 — <https://github.com/123huaiyy/LiveContainer-Ultimate>
- 本仓库：AGPL-3.0 — 见 `LICENSE`

## 4. 补丁包内原样再分发的第三方组件

以下组件包含在上游 IPA 中，本仓库**未做任何修改**，其原始许可证继续适用：

| 组件 | 来源 | 许可证 |
| --- | --- | --- |
| SideStore | <https://github.com/SideStore/SideStore> | AGPL-3.0 |
| SideSign | <https://github.com/SideStore/SideSign> | 见其仓库 |
| StikDebug | <https://github.com/StikDebug/StikDebug> | AGPL-3.0 |
| StikJIT | <https://github.com/StikDebug/StikJIT> | MPL-2.0 |
| idevice | <https://github.com/jkcoxson/idevice> | MIT |

## 5. 文档与事实引用

README 中涉及的 Apple 官方说明仅做要点转述并附原文链接，未整段复制：

- Apple Developer Documentation — `LSSupportsGameMode`：<https://developer.apple.com/documentation/bundleresources/information-property-list/lssupportsgamemode>
- Apple Developer Documentation — `GCSupportsGameMode`：<https://developer.apple.com/documentation/bundleresources/information-property-list/gcsupportsgamemode>
- Apple Developer Forums — How to Enable Game Mode：<https://origin-devforums-mdn.apple.com/forums/thread/782343>
- Apple 支持 105118 — 使用游戏模式：<https://support.apple.com/zh-cn/105118>

对 LiveContainer-Ultimate 仓库事实的引用（Info.plist 取值、文档描述）均给出原仓库文件链接。

## 6. 商标、隐私与免责

- Apple、iPhone、iPad、iOS、Siri、Apple Intelligence 等为 Apple Inc. 的商标；LiveContainer、SideStore、StikDebug 等为其各自所有者的名称或商标。本仓库与上述公司或项目无关联、未获授权或背书。
- 原包与补丁包均为 ad-hoc 签名形态，**不包含**任何个人 Apple ID、证书、私钥、`embedded.mobileprovision` 或设备配对文件。安装时由用户自己的签名工具与证书完成重签。
- 本仓库按「现状」提供，不附带任何明示或暗示担保；使用风险由使用者自行承担。
