# WordPress Git Backup: Save Pages, Posts and Menus to Git, Without a Plugin

![Two tall stacks of paper in front of the words WordPress Git Backup](images/banner.png)

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

WordPress Git Backup saves the text of your WordPress site as plain files, so Git can show you what changed, when, and what it said before. It uses the REST API that WordPress already has, so there is no plugin to install. It only reads from your site.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Leave a tip" height="46"></a>
</p>

**Why this one**

- **Nothing to install on your site**: it uses the REST API that WordPress already has
- **Only reads**: it never writes to your site
- **Shows what changed**: every page is a text file, so Git shows each edited line

> [!NOTE]
> **Early version (0.1).** This is a history of your text, not a full site backup. Keep your normal database and file backup too.

![Demo: WordPress Git Backup](images/demo.gif)

## What has been tested

| Setup | Status |
| --- | --- |
| WordPress 7.2 in Docker, 123 pages including drafts | 144 files saved. A changed page was shown correctly. |
| Without a password | Only published content was saved, as expected |
| The daily GitHub Actions example, shared hosting, WooCommerce, page builders | Not tested |

## What it does

- Saves pages, posts, block templates and other content types that the REST API shows, one file each.
- Saves menus, categories, tags and the media list as JSON.
- With an application password it also saves drafts, scheduled and private pages.
- `diff` shows what changed on the site since the last save, without writing anything.

## Prerequisites and dependencies

| What | Needed? | How you get it |
| --- | --- | --- |
| Windows, macOS, Linux | Yes | Tested on Windows 11 |
| Python 3.11+ | Yes | `winget install Python.Python.3.13` |
| Git | Yes | `winget install Git.Git` |
| WordPress 5.6+ | Yes | With the REST API on, which is the default. Menus need 5.9 or newer. |
| Application password | Optional | wp-admin → Users → Profile → Application Passwords |

## Quick start

![Four steps: password, pull, commit, diff](images/steps.png)

1. Create a **private** repo on GitHub and copy `wp_git_backup.py` into it.
2. Create an application password in WordPress.
3. Run `pull` as shown below, then commit the `content` folder.
4. For a daily copy, put [`example/backup.yml`](example/backup.yml) in `.github/workflows/` and add the three secrets it names.

## What keeps your data safe

- Every request is a GET. The tool has no code that can change your site.
- It sends the password only over HTTPS and never follows a redirect to another address.
- It reads the whole site before it writes, so an error does not leave half a backup.
- The GitHub example stops if the repo is public, because drafts would become visible.

## Command line

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## Use it with Claude Code, Codex or another AI CLI

[`AGENTS.md`](AGENTS.md) tells the agent how to run it safely. Open your tool in the cloned folder and paste:

> Read AGENTS.md. Run the simulation, explain the result, and ask me before you change anything.

## How it compares

| Tool | Installed on your site |
|---|---|
| **WordPress Git Backup** | **Nothing** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | A plugin |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | A plugin, 7.6 MB |

Checked on 30 December 2026. UpdraftPlus backs up the whole site, with its database and files. This tool saves only pages, posts and menus, so keep a full backup too.

## FAQ

**Can it put an old version back?** No. Open the old file in Git, copy the text and paste it into the WordPress editor.

**Does it save pictures?** No, only the list with their addresses.

**Why do I get error 401 or 403?** Check the user name and password. Some hosts and security plugins also block the REST API.

**Can I use a public repo?** Only without a password. With one, drafts and private pages are saved too.

## More free tools

- [SD Archive](https://github.com/johhhnny-sins/sd-archive): Copy SD cards to two drives and verify every file
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure): Batch exposure and white balance in Lightroom Classic, learned from your own edits
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup): Find the RAW photos you never exported and move them aside
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker): Make delivered JPG photos about three times smaller, with undo
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup): Copy photos from an Android phone to a PC over USB, verified
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android): Turn off Android bloatware over ADB, no root, reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv): Free up memory on a rooted LG webOS TV
- [Remap LG Remote](https://github.com/johhhnny-sins/remap-lg-remote): Make any button of an LG Magic Remote work as another one, on a rooted webOS TV
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator): Turn foreign radio into text on your PC, with an MCP server for Claude

## Contributing

Open an [issue](../../issues) with your WordPress version and the message you got. Never post your password or private content.

Questions or ideas? Ask in [Discussions](../../discussions).

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free for noncommercial use. For commercial use, ask first in an [issue](../../issues). Independent project, not affiliated with WordPress, GitHub. Use at your own risk.

The banner uses two photos from Pixabay ([main photo](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/), [thumbs-up](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), which stay under the [Pixabay Content License](https://pixabay.com/service/license-summary/).
