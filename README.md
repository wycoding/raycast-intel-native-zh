# Raycast Intel 简体中文补丁

给 **Intel Mac 上的 Raycast 1.104.39** 加上简体中文界面。补丁使用你本机安装的官方 Raycast，生成一个可以单独打开的离线试用副本。

[兼容性](#兼容性) · [安装与试用](#安装与试用) · [恢复与移除](#恢复与移除) · [常见问题](#常见问题)

## 兼容性

| 项目 | 要求或已验证范围 |
| --- | --- |
| 芯片 | Intel Mac（`x86_64`） |
| Raycast | 官方 **1.104.39（构建 0）**，须匹配可执行文件指纹 |
| macOS | 已在 **Sequoia 15.8.3（24H241）** 实测 |
| 运行环境 | 双击工具内置 Python。源码命令需要 Python 3.8 或更高版本 |

## 汉化范围

- **主窗口与操作面板**：搜索提示、欢迎和建议分组、部分内置命令、操作搜索和空结果提示。
- **设置页**：已实机检查常规、扩展、AI、云同步、账户、组织、高级和关于。各页覆盖部分标题、说明、选项与控件。
- **内置扩展与命令**：第 4 轮新增并实测 9 个扩展或分组、10 个普通命令和 14 个 AI 命令的标题，另有部分详情说明与设置。
- **常用命令页**：覆盖计算历史、创建快捷链接、表情与符号的部分界面。实测从本机 macOS 词表匹配了 1,882 条中文表情名称，并核对了中英文搜索。

部分结果类型、子页面和详情说明仍有英文。第三方扩展、商店联网、账户登录、全局快捷键与系统集成未完成验证。试用副本采用独立的应用标识和离线沙盒，适合体验汉化与基础功能。

## 安装与试用

两种方式都需要先在 Intel Mac 上安装官方 **Raycast 1.104.39（构建 0）**。汉化会生成独立的中文副本。

### 方式一 · 双击 App（免装 Python）

**[下载双击工具 ZIP（v0.1.0）](https://github.com/wycoding/raycast-intel-native-zh/releases/download/v0.1.0/Raycast-Intel-1.104.39-ZH-tool.zip)** · [发布说明](https://github.com/wycoding/raycast-intel-native-zh/releases/tag/v0.1.0)

下载后解压，双击「Raycast Intel 汉化工具」，点击「生成中文副本」。退出正在运行的 Raycast，再点击「打开中文副本」。

这是未通过 Apple 公证的预览包，从 GitHub 下载后，macOS Gatekeeper 可能拦截。也可以使用下方的脚本方式。

### 方式二 · 执行脚本（需要 Python 3.8+）

[下载源码 ZIP](https://github.com/wycoding/raycast-intel-native-zh/archive/refs/heads/main.zip)，或克隆仓库。在解压后的源码目录打开终端，执行以下命令。

```sh
python3 patch.py
```

脚本会检查版本、签名和文件指纹。生成后，退出正在运行的 Raycast，在 Finder 打开输出中 `app` 字段指向的中文副本。副本默认写入 `~/Library/Application Support/Raycast Intel Zh/`。

如需指定其他官方应用路径或输出目录，使用以下命令。

```sh
python3 patch.py --source '/路径/Raycast.app' --output-dir "$HOME/中文试用"
```

## 恢复与移除

1. 退出中文试用副本。
2. 点击「返回官方 Raycast」，或从「应用程序」打开官方 Raycast，即可回到原来的界面和配置。
3. 如需移除试用版，点击「在访达中显示」，将本次生成的预览目录移到废纸篓。源码命令输出的 `bundle_id` 和 `keychain_label` 可用于定位对应的沙盒容器和钥匙串条目。

如需生成同一环境下的英文对照副本，运行 `python3 patch.py --english`。

## 常见问题

### 要先卸载 Raycast 吗？

不用。生成中文副本需要本机已有的官方 Raycast，安装后保留官方应用和正式配置。

### 为什么同样显示 1.104.39，脚本还是拒绝运行？

补丁针对特定 Intel 构建。脚本还会校验构建号、官方签名和可执行文件的 SHA-256，同名版本的其他构建可能不匹配。

### 为什么输入英文找不到某个命令？

Raycast 的搜索会使用显示名称。改名后，部分英文原名失去匹配。可以搜「浏览器」「创建扩展」「查快捷链接」等中文标题。

### 副本打不开怎么办？

工具和副本均使用本地临时签名（ad hoc）。从浏览器或邮件收到的工具 ZIP 经解压后，Gatekeeper 可能拦截。同机解压可启动仅代表本地测试结果。公开分发需授权的 Developer ID 签名和 Apple 公证。遇到拦截或钥匙串授权提示时，可退出副本并打开官方版。 [Apple 公证要求](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)

## 构建双击工具

在 Intel Mac 上准备 Xcode Command Line Tools 和 uv 0.13.12。运行 `uv python install 3.12.16`，所用 Python Build Standalone 构建号为 `20261201`。下载该版本的 `cpython-3.12.16+20261201-x86_64-apple-darwin-pgo+lto-full.tar.zst` 以提取运行时许可。 [运行时及许可归档](https://github.com/astral-sh/python-build-standalone/releases/tag/20261201)

```sh
macos/build.sh /路径/cpython-3.12.16+20261201-x86_64-apple-darwin-pgo+lto-full.tar.zst /路径/新输出目录
```

输出目录应尚不存在。构建脚本校验归档 SHA-256，生成本地签名的工具 App 和 ZIP。ZIP 包含工具、使用说明和应用包内的运行时许可。

## 许可

这是面向 Intel Mac 的非官方项目。仓库中的原创补丁代码和译文采用 [MIT 许可](LICENSE)。Raycast 应用由用户提供，生成的试用 App 留在本机。
