# LiveContainer-Ultimate NoGameMode（去游戏模式补丁版）

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-orange.svg)](LICENSE)

> **非官方修改版声明**
> 本仓库由 GitHub 用户 [@koosq](https://github.com/koosq) 独立维护，**不是** [LiveContainer](https://github.com/LiveContainer/LiveContainer)、[LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate)、SideStore 或 Apple 的官方项目，也未获得上述项目的背书或认可。
> 本仓库发布的 IPA 是对上游公开 Release 安装包的**修改版**（修改日期：**2026-12-30**）：仅改动了两个 `Info.plist` 里的 3 组键值并重新打包，详见[改动明细](#2-改动明细)。

*English summary: Unofficial repack of [LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate) (pure Ultimate edition, not ThemeMod) with `LSSupportsGameMode` / `GCSupportsGameMode` set to `false` and `LSApplicationCategoryType` reset to `public.app-category.education`, so iOS no longer auto-enables Game Mode when LiveContainer opens. No executable or resource other than the two Info.plist files was changed. Licensed under AGPL-3.0; see [NOTICE.md](NOTICE.md) for the modification notice and corresponding-source statement.*

---

## 1. 背景与根因

### 现象

安装 LiveContainer-Ultimate（3.8.14 及之后的版本）后，打开 LiveContainer 时 iOS 会自动进入「游戏模式」（状态栏/控制中心可见游戏模式提示），后台任务被降低优先级；有用户反馈此时 Siri / Apple Intelligence 无法正常唤醒或响应变慢。

### 根因：不是系统 Bug，是 IPA 里写死了游戏模式声明

iOS 依据 App 自身 `Info.plist` 里的声明来决定是否为其开启游戏模式（Apple 官方文档：[LSSupportsGameMode](https://developer.apple.com/documentation/bundleresources/information-property-list/lssupportsgamemode)、[GCSupportsGameMode](https://developer.apple.com/documentation/bundleresources/information-property-list/gcsupportsgamemode)）。核对上游产物后确认：

| 键 | 上游官方 LiveContainer（`main`，2026-12-30 核查） | Ultimate 3.8.18.4 / 3.8.18.6 纯净版 |
| --- | --- | --- |
| `GCSupportsGameMode` | 无此键 | `true` |
| `LSSupportsGameMode` | 无此键 | `true` |
| `LSApplicationCategoryType` | `public.app-category.education` | `public.app-category.games` |

并且这个配置同时出现在两个 bundle 里，全包 1662 个文件中只有这两处：

- `Payload/LiveContainer.app/Info.plist`（主程序）
- `Payload/LiveContainer.app/PlugIns/LiveProcess.appex/Info.plist`（多任务模式下的客体进程宿主）

Ultimate 作者自己的文档也写明了这是有意为之：

- [修改前后对比与编译测试报告.md](https://github.com/123huaiyy/LiveContainer-Ultimate/blob/32018419d1af1431b39518f6201b9d00e56f23e3/docs/%E4%BF%AE%E6%94%B9%E5%89%8D%E5%90%8E%E5%AF%B9%E6%AF%94%E4%B8%8E%E7%BC%96%E8%AF%91%E6%B5%8B%E8%AF%95%E6%8A%A5%E5%91%8A.md)：原版为 `education`、未开启游戏模式；Ultimate「已开启（LS+GC=true, `games`）」。
- [README.md](https://github.com/123huaiyy/LiveContainer-Ultimate/blob/32018419d1af1431b39518f6201b9d00e56f23e3/README.md)：特性清单第 5 项「系统游戏模式 & 性能与 JIT 中心」。

### 苹果官方对这两个键的说明（要点转述）

- `GCSupportsGameMode`：旧键，iOS/iPadOS 18.0+ 使用；设为 `true` 即声明支持游戏模式，系统在运行时决定是否开启。Apple 开发者论坛说明：**要关闭游戏模式，把它设为 `false`**。
- `LSSupportsGameMode`：iOS/iPadOS 18.6+、macOS 26+ 使用；官方文档原文大意：启动游戏时游戏模式会自动打开并减少后台活动；将此键设为 `NO` 可关闭该 App 的游戏模式。
- 游戏模式会「减少后台任务占用的 CPU 和 GPU，优先支持游戏运行」（[Apple 支持 105118 · 使用游戏模式](https://support.apple.com/zh-cn/105118)）。Siri / Apple Intelligence 的后台处理与唤醒调度依赖系统后台资源，因此把 LiveContainer 伪装成游戏会干扰其正常工作。

---

## 2. 改动明细

**基准**：上游 [LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate) 的**纯净版**资产 `LiveContainer-SideStore-3.8.18-Ultimate.ipa`（**不是** ThemeMod 主题版）。两个基线的官方 SHA-256 均与上游 `SHA256SUMS.txt` 逐字节吻合。

| 文件 | 键 | Ultimate 原值 | 补丁后 | 说明 |
| --- | --- | --- | --- | --- |
| `Payload/LiveContainer.app/Info.plist` | `GCSupportsGameMode` | `true` | `false` | 关闭游戏模式声明 |
| 同上 | `LSSupportsGameMode` | `true` | `false` | 关闭游戏模式声明 |
| 同上 | `LSApplicationCategoryType` | `public.app-category.games` | `public.app-category.education` | 改回上游官方 LiveContainer 使用的分类 |
| `Payload/LiveContainer.app/PlugIns/LiveProcess.appex/Info.plist` | `GCSupportsGameMode` | `true` | `false` | 多任务宿主扩展同步关闭 |
| 同上 | `LSSupportsGameMode` | `true` | `false` | 多任务宿主扩展同步关闭 |

其他改动仅有一处打包层面处理：

- 删除 `Payload/LiveContainer.app/_CodeSignature/CodeResources` 和 `Payload/LiveContainer.app/PlugIns/LiveProcess.appex/_CodeSignature/CodeResources`。因为这两个 bundle 的 `Info.plist` 变了，原 ad-hoc 签名清单里的哈希已失效；安装时由 SideStore / AltStore 用**你自己的证书**重新签名并重建。

未改动的部分（已逐文件 SHA-256 比对确认）：

- 3.8.18.4 与 3.8.18.6 两个补丁包相对各自原包，各有 1662 个文件；除上表 2 个 `Info.plist` 外，其余 1660 个文件（所有可执行文件、动态库、框架、扩展、资源、`universal.js` 等）**字节级完全一致**，仅少了上述 2 个旧 `CodeResources`。
- 未包含 ThemeMod 版内嵌的 `LCAnimeTheme`、`LCModHub`、`LCQuickSwitcher` 或任何 `.lctheme` 文件。
- 保留 `CADisableMinimumFrameDurationOnPhone = true`（ProMotion 高刷声明）原样不动。
- 原包为 **ad-hoc 签名**，不含 `embedded.mobileprovision`、不含任何 Apple ID、证书、私钥或配对文件；补丁包同样不含。

---

## 3. 版本、下载与校验

Release 资产清单（`Releases` 页面）：

| 补丁包 | 基于的上游版本 | 大小（字节） | 补丁包 SHA-256 |
| --- | --- | ---: | --- |
| `LiveContainer-SideStore-3.8.18.6-Ultimate-NoGameMode.ipa` | Ultimate [v3.8.18.6-ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate/releases/tag/v3.8.18.6-ultimate) 纯净版 | 87,098,670 | `6119cd9eb40e2498aa02b6c11fbc2f3d9ef863f1c676e61a538d93ada0429794` |
| `LiveContainer-SideStore-3.8.18.4-Ultimate-NoGameMode.ipa` | Ultimate [v3.8.18.4-ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate/releases/tag/v3.8.18.4-ultimate) 纯净版 | 87,072,078 | `79dfd18dafe90a4638628e64da8a6eb64a0d4da6faaf0944bd5ebc8e79b93a0a` |

上游原包 SHA-256（与上游 `SHA256SUMS.txt` 核对一致）：

| 上游原包 | 大小（字节） | 官方 SHA-256 |
| --- | ---: | --- |
| `v3.8.18.6-ultimate/LiveContainer-SideStore-3.8.18-Ultimate.ipa` | 86,985,539 | `f19342a1b3ab70281e8c0a04e6ade0de80408228d9e4caa8139d975a67cbbf53` |
| `v3.8.18.4-ultimate/LiveContainer-SideStore-3.8.18-Ultimate.ipa` | 86,958,332 | `64dd1e1c0b24b538efeafddf9bb8efd148aa1abf8fddf5f0e433a0519f4f5bb6` |

校验方法（macOS 终端）：

```bash
shasum -a 256 LiveContainer-SideStore-3.8.18.6-Ultimate-NoGameMode.ipa
# 期望：6119cd9eb40e2498aa02b6c11fbc2f3d9ef863f1c676e61a538d93ada0429794
```

Release 同时附带：`patch_nogamemode.sh`（补丁脚本）、`SHA256SUMS.txt`（校验清单）、`nogamemode.json`（SideStore 更新源，见下文）。

> 两个版本号的关系：3.8.18.4 与 3.8.18.6 的 LiveContainer 均为 3.8.18（build 3818.4 / 3818.6），游戏模式配置完全相同；3.8.18.6 是上游最新版，修复了 ThemeMod 版「跟随系统外观」冷启动黑屏闪退问题。**推荐安装 3.8.18.6**。

---

## 4. 安装方法

> **重要**：补丁包移除了两处旧签名清单，必须以重新签名的方式安装（SideStore / AltStore / iloader 等使用你自己的 Apple ID 证书）。**不能**直接把文件拖进已安装的 App 覆盖，也不要使用任何在线签名或他人证书。
> 覆盖安装同 Bundle ID（`com.kdt.livecontainer`）会被 SideStore 视为更新；按上游说明，导入 IPA 覆盖安装通常保留已安装的客体应用、存档与容器，但**强烈建议先在 LiveContainer 内备份客体应用数据**。

### 方法 A：SideStore 导入 IPA（推荐）

1. 把对应版本的 `*-NoGameMode.ipa` 存到手机「文件」App（隔空投送或从 iCloud Drive 下载）。
2. 打开 SideStore（内置的或独立的均可）→「我的应用（My Apps）」→ 右上角 `+` → 选择该 IPA。
3. 弹窗询问是否保留扩展时选「保留扩展（Keep App Extensions）」（上游 README 的同一提示）。
4. 安装完成后打开 LiveContainer，按下一节验证。

### 方法 B：SideStore 更新源

1. SideStore →「来源（Sources）」→ 添加：
   `https://github.com/koosq/LiveContainer-NoGameMode/releases/latest/download/nogamemode.json`
2. 到「我的应用」里更新 LiveContainer。
3. **不要同时订阅**上游 Ultimate 的 `ultimate.json` 与本更新源：两者 Bundle ID 相同，同订阅会在更新时互相覆盖回对方版本。

### 回退

- 重新安装上游官方 Ultimate 纯净版 IPA（来源：[LiveContainer-Ultimate Releases](https://github.com/123huaiyy/LiveContainer-Ultimate/releases)），或移除本更新源后刷新。
- 回退后游戏模式声明会恢复，即恢复上游默认行为。

### 不改包时的临时办法

按 [Apple 支持 105118](https://support.apple.com/zh-cn/105118)：LiveContainer 全屏时打开控制中心 → 顶部「游戏覆层（Game Overlay）」→「控制项目」→ 点「游戏模式」关闭。官方说明称以此方式关闭后，对该 App 会持续保持关闭直到再次手动开启；但该状态属于系统侧记录，重装、换机或系统升级后可能失效，所以本仓库选择从 IPA 源头关闭。

---

## 5. 验证方法

### 在手机上（安装后）

打开 LiveContainer → **设置 → 性能与 JIT 中心**，查看「系统游戏模式配置」一行（该诊断来自上游源码 `LCPerformanceJITCenterView.swift` 的 `gameModeSummary`）：

- 打补丁前：`已配置 (LS+GC=true, games)`
- 打补丁后：`部分缺失 (LS=false, GC=false, cat=public.app-category.education)`

同时全屏使用 LiveContainer（或运行其中的客体应用）时，控制中心不再出现游戏模式/游戏覆层提示（系统是否显示横幅取决于 iOS 版本与全屏场景触发条件）。

### 在电脑上（安装前）

```bash
unzip -p LiveContainer-SideStore-3.8.18.6-Ultimate-NoGameMode.ipa \
  Payload/LiveContainer.app/Info.plist | plutil -p - | grep -E "GameMode|CategoryType"
# 期望输出：
#   "GCSupportsGameMode" => false
#   "LSApplicationCategoryType" => "public.app-category.education"
#   "LSSupportsGameMode" => false

unzip -p LiveContainer-SideStore-3.8.18.6-Ultimate-NoGameMode.ipa \
  Payload/LiveContainer.app/PlugIns/LiveProcess.appex/Info.plist | plutil -p - | grep -E "GameMode"
# 期望输出：
#   "GCSupportsGameMode" => false
#   "LSSupportsGameMode" => false
```

---

## 6. 自行复现 / 给未来版本打补丁

本仓库的补丁脚本只依赖 macOS 自带的 `unzip`、`zip`、`plutil`、`shasum`：

```bash
./patch_nogamemode.sh LiveContainer-SideStore-3.8.18-Ultimate.ipa out-NoGameMode.ipa
```

脚本步骤：

1. 解包输入 IPA；
2. 把 `LiveContainer.app/Info.plist` 与 `PlugIns/LiveProcess.appex/Info.plist` 的 `GCSupportsGameMode`、`LSSupportsGameMode` 置为 `false`；
3. 把主程序 `LSApplicationCategoryType` 改为 `public.app-category.education`；
4. 删除这两个 bundle 的旧 `_CodeSignature`；
5. 重新压缩为 `Payload/` 结构并打印 SHA-256。

从源码构建（等价做法）：Fork [LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate) → 修改 `LiveContainer/LiveContainer/Info.plist`、`LiveContainer/LiveProcess/Info.plist` 中的上述键值 → 在 GitHub Actions 手动运行上游的 *Build LiveContainer 3.8.18 Ultimate* 工作流。注意：上游仓库的构建流程会从旧安装包中复用 SideStore、StikDebug 等预编译组件并核对哈希，请遵守其仓库的许可证与说明。

---

## 7. 局限与未验证事项

- **未在真机实测**：本仓库维护者完成的是：核对上游官方 SHA-256 → 解包 → 改 plist → 重打包 → `unzip -t` 完整性校验 → 逐文件 SHA-256 比对（确认仅 2 个 plist 不同）→ 重新解包回读 plist 值。**SideStore 重新签名并安装到真机、以及安装后 Siri / Apple Intelligence 是否恢复，均未经真机实测。**
- **效果原理依据**：来自 Apple 官方文档对 `GCSupportsGameMode` / `LSSupportsGameMode` 的描述与上游文档的配置记录，而非本仓库自行测得的量化数据。
- **副作用（权衡）**：关闭后，运行在 LiveContainer 中的客体应用（包括游戏类客体）也不会再触发系统游戏模式，因为宿主不向系统声明支持；客体需要高帧率时可依赖 `CADisableMinimumFrameDurationOnPhone`（已保留）与系统自身调度。若你需要游戏模式，请使用上游原版。
- **仅基于纯净版 Ultimate**：未处理 ThemeMod 资产；未处理上游其他变体（如更新源 JSON 指向的资产）。上游未来版本若改动键名或追加其他声明，脚本可能需同步更新。
- **不做任何功能增强**：本仓库不修上游 bug、不加功能，也不包含任何绕过签名/绕过付费的内容。

---

## 8. 合规、许可与开源引用

### 许可证

本仓库及其发布的补丁包遵循上游的 **[GNU Affero General Public License v3.0（AGPL-3.0）](LICENSE)**。完整许可证文本见 [`LICENSE`](LICENSE)（与上游仓库一致）。详细的修改声明、对应源码声明与第三方组件许可见 [`NOTICE.md`](NOTICE.md)。

### 我们如何使用他人的成果（合规边界）

| 来源 | 作者/组织 | 许可证 | 本仓库如何使用 |
| --- | --- | --- | --- |
| [LiveContainer](https://github.com/LiveContainer/LiveContainer) | LiveContainer 贡献者 | AGPL-3.0 | 上游项目；本仓库仅引用其 `Info.plist` 当前的官方取值（`education`）作为恢复基准，未复制其代码 |
| [LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate) | [@123huaiyy](https://github.com/123huaiyy) | AGPL-3.0 | 本补丁包的**二进制基线**（公开 Release 资产）与修改说明的事实来源；按其许可证要求提供修改声明与对应源码指引（见 NOTICE.md） |
| [SideStore](https://github.com/SideStore/SideStore) / [SideSign](https://github.com/SideStore/SideSign) | SideStore 组织 | SideStore: AGPL-3.0（SideSign 见其仓库） | 作为上游 IPA 的内置组件原样再分发，未做任何修改 |
| [StikDebug](https://github.com/StikDebug/StikDebug) / [StikJIT](https://github.com/StikDebug/StikJIT) / [idevice](https://github.com/jkcoxson/idevice) | StephenDev0 / jkcoxson 等 | 依次 AGPL-3.0 / MPL-2.0 / MIT | 作为上游 IPA 的内置组件原样再分发，未做任何修改 |
| Apple Developer Documentation / Apple 支持 | Apple Inc. | 文档引用 | 仅以要点转述 + 链接方式引用官方说明（`LSSupportsGameMode`、`GCSupportsGameMode`、支持文章 105118），未大段复制原文 |

### 对应源码（AGPL-3.0 §6）

补丁包对应的完整源码为下列两项的组合：

1. 上游 LiveContainer-Ultimate 构建源码树：[123huaiyy/LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate)，发布元数据对应的提交为 `32018419d1af1431b39518f6201b9d00e56f23e3`（tag：`v3.8.18.4-ultimate` / `v3.8.18.6-ultimate`）；
2. 本仓库的修改脚本 `patch_nogamemode.sh`（即全部修改内容：两个 plist 的 6 处键值与删除 2 个旧签名清单）。

任何收到本补丁包的用户都可以凭上述两项，用本仓库脚本或上游 Actions 工作流完整重建出等价的 IPA。

### 商标与免责声明

- Apple、iPhone、iPad、iOS、Siri、Apple Intelligence、App Store 是 Apple Inc. 在美国及其他国家/地区的商标；LiveContainer、SideStore、StikDebug 等为其各自所有者的名称或商标。本仓库与上述公司或项目**没有关联、合作或背书关系**。
- 本仓库内容按「现状」提供，不附带任何明示或暗示的担保；使用、安装与分发须遵守你所在地区的法律法规及 Apple 的相关条款。因使用本仓库产物造成的任何损失（包括但不限于无法启动、数据丢失、签名失效、Apple ID 风控）由使用者自行承担。
- 本仓库不包含任何 Apple ID 凭据、证书、私钥、描述文件或设备配对文件。若你在上游 IPA 中发现此类内容，请告知维护者。

---

## 9. 参考与致谢

感谢上游项目的开源工作：

- [LiveContainer](https://github.com/LiveContainer/LiveContainer) — AGPL-3.0
- [LiveContainer-Ultimate](https://github.com/123huaiyy/LiveContainer-Ultimate) — AGPL-3.0
- [SideStore](https://github.com/SideStore/SideStore) · [SideSign](https://github.com/SideStore/SideSign)
- [StikDebug](https://github.com/StikDebug/StikDebug) · [StikJIT](https://github.com/StikDebug/StikJIT) · [idevice](https://github.com/jkcoxson/idevice)

参考文档：

- [Apple Developer Documentation — LSSupportsGameMode](https://developer.apple.com/documentation/bundleresources/information-property-list/lssupportsgamemode)
- [Apple Developer Documentation — GCSupportsGameMode](https://developer.apple.com/documentation/bundleresources/information-property-list/gcsupportsgamemode)
- [Apple Developer Forums — How to Enable Game Mode](https://origin-devforums-mdn.apple.com/forums/thread/782343)
- [Apple 支持 105118 — 使用游戏模式](https://support.apple.com/zh-cn/105118)

相关上游源码位置（供核对）：

- [LiveContainer/Info.plist（Ultimate）](https://github.com/123huaiyy/LiveContainer-Ultimate/blob/32018419d1af1431b39518f6201b9d00e56f23e3/LiveContainer/LiveContainer/Info.plist)
- [LiveProcess/Info.plist（Ultimate）](https://github.com/123huaiyy/LiveContainer-Ultimate/blob/32018419d1af1431b39518f6201b9d00e56f23e3/LiveContainer/LiveProcess/Info.plist)
- [LCPerformanceJITCenterView.swift（游戏模式诊断行）](https://github.com/123huaiyy/LiveContainer-Ultimate/blob/32018419d1af1431b39518f6201b9d00e56f23e3/LiveContainer/LiveContainerSwiftUI/Views/Settings/LCPerformanceJITCenterView.swift)
