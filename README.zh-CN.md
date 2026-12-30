# WordPress Git Backup：把页面、文章和菜单保存到 Git，无需插件

![两摞高高的纸张，背后是 WordPress Git Backup 字样](images/banner.png)

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

WordPress Git Backup 把 WordPress 网站的文字内容保存为普通文件，让 Git 告诉你改了什么、什么时候改的、之前是怎么写的。它使用 WordPress 自带的 REST API，不需要安装插件，并且只读取网站内容。

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="打赏支持" height="46"></a>
</p>

**为什么选它**

- **网站上无需安装任何东西**：使用 WordPress 自带的 REST API
- **只读**：绝不会向你的网站写入内容
- **清楚显示变化**：每个页面都是文本文件，Git 会显示每一行修改

> [!NOTE]
> **早期版本 (0.1)。** 它保存的是文字的历史版本，不是整站备份。请继续保留常规的数据库和文件备份。

![演示: WordPress Git Backup](images/demo.gif)

## 测试情况

| 环境 | 结果 |
| --- | --- |
| Docker 中的 WordPress 7.2，123 个页面，包括草稿 | 保存了 144 个文件，修改过的页面能正确显示差异。 |
| 不使用密码 | 只保存了已发布的内容，符合预期 |
| 每日 GitHub Actions 示例、共享主机、WooCommerce、页面构建器 | 未测试 |

## 功能

- 保存 REST API 中可见的页面、文章、区块模板和其他内容类型，每项一个文件。
- 以 JSON 格式保存菜单、分类、标签和媒体列表。
- 使用应用程序密码时，还会保存草稿、定时发布和私密页面。
- `diff` 显示自上次保存以来网站上的变化，不写入任何内容。

## 系统要求和依赖

| 项目 | 是否必需 | 获取方式 |
| --- | --- | --- |
| Windows, macOS, Linux | 是 | 已在 Windows 11 上测试 |
| Python 3.11+ | 是 | `winget install Python.Python.3.13` |
| Git | 是 | `winget install Git.Git` |
| WordPress 5.6+ | 是 | 需要启用 REST API（默认已启用）。保存菜单需要 5.9 或更高版本。 |
| 应用程序密码 | 可选 | wp-admin → 用户 → 个人资料 → 应用程序密码 |

## 快速开始

![四个步骤：密码、拉取、提交、对比](images/steps.png)

1. 在 GitHub 上创建一个**私有**仓库，把 `wp_git_backup.py` 复制进去。
2. 在 WordPress 中创建应用程序密码。
3. 按下面的命令运行 `pull`，然后提交 `content` 文件夹。
4. 如需每日备份，把 [`example/backup.yml`](example/backup.yml) 放到 `.github/workflows/`，并添加其中列出的三个 secret。

## 如何保护你的数据

- 所有请求都是 GET，工具中没有任何可以更改网站的代码。
- 密码只通过 HTTPS 发送，绝不会跟随重定向发往其他地址。
- 先读取整个网站再写入，所以出错时不会留下不完整的备份。
- 如果仓库是公开的，GitHub 示例会停止运行，以免草稿被公开。

## 命令行

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## 配合 Claude Code、Codex 或其他 AI 命令行工具使用

[`AGENTS.md`](AGENTS.md) 会告诉 AI 如何安全操作。在克隆的文件夹中打开你的工具，然后粘贴：

> 阅读 AGENTS.md。先运行模拟，向我解释结果，在做任何更改之前先问我。

## 与其他工具对比

| 工具 | 需要安装到网站上的内容 |
|---|---|
| **WordPress Git Backup** | **无需安装** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | 一个插件 |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | 一个插件，7.6 MB |

核对日期：2026 年 12 月 30 日。UpdraftPlus 会备份整个网站，包括数据库和文件。本工具只保存页面、文章和菜单，因此仍需保留完整备份。

## 常见问题

**可以恢复旧版本吗？** 不可以。请在 Git 中打开旧文件，复制文字，再粘贴到 WordPress 编辑器中。

**会保存图片吗？** 不会，只保存图片地址列表。

**为什么出现 401 或 403 错误？** 请检查用户名和密码。有些主机和安全插件也会屏蔽 REST API。

**可以使用公开仓库吗？** 只有在不使用密码时才可以。使用密码会同时保存草稿和私密页面。

## 更多免费工具

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.zh-CN.md): 将 SD 卡复制到两个硬盘并校验每个文件
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.zh-CN.md): 在 Lightroom Classic 中批量调整曝光和白平衡，从你自己的修图中学习
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.zh-CN.md): 找出从未导出的 RAW 照片并移到单独的文件夹
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.zh-CN.md): 将已交付的 JPG 照片缩小到约三分之一，可撤销
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.zh-CN.md): 通过 USB 将安卓手机照片复制到电脑并校验
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.zh-CN.md): 通过 ADB 停用安卓预装软件，无需 root，可恢复
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.zh-CN.md): 为已 root 的 LG webOS 电视释放内存
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.zh-CN.md): 在电脑上把外语广播转成文字，并为 Claude 提供 MCP 服务器

## 参与贡献

请提交 [issue](../../issues)，写明 WordPress 版本和看到的提示。切勿发布密码或私密内容。

有问题或想法？欢迎到 [Discussions](../../discussions) 交流。

## 许可证

[PolyForm Noncommercial 1.0.0](LICENSE)。 非商业用途免费。商业用途请先通过 [issue](../../issues) 联系。 本项目为独立项目，与 WordPress, GitHub 无关。使用风险由你自行承担。

横幅中的两张照片来自 Pixabay（[主图](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/)、[竖起大拇指的手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)），仍适用 [Pixabay 内容许可](https://pixabay.com/service/license-summary/)。
