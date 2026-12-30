# WordPress Git Backup：固定ページ、投稿、メニューを Git に保存、プラグイン不要

![高く積まれた 2 つの紙の束と、その後ろの WordPress Git Backup の文字](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

WordPress Git Backup は、WordPress サイトの文章を普通のファイルとして保存します。何がいつ変わり、以前は何と書かれていたかを Git で確認できます。WordPress に標準で備わる REST API を使うため、プラグインは不要です。サイトからは読み取るだけです。

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="チップを送る" height="46"></a>
</p>

**選ぶ理由**

- **サイトへのインストールは不要**：WordPress 標準の REST API を使います
- **読み取り専用**：サイトに書き込むことはありません
- **変更点がわかる**：各ページがテキストファイルなので、Git で変更行を確認できます

> [!NOTE]
> **初期バージョン (0.1) です。** これは文章の履歴であり、サイト全体のバックアップではありません。データベースとファイルの通常のバックアップも続けてください。

![デモ: WordPress Git Backup](images/demo.gif)

## テスト状況

| 環境 | 結果 |
| --- | --- |
| Docker 上の WordPress 7.2、下書きを含む 123 ページ | 144 ファイルを保存し、変更したページも正しく表示されました。 |
| パスワードなし | 想定どおり、公開済みの内容だけが保存されました |
| 毎日実行する GitHub Actions の例、共有サーバー、WooCommerce、ページビルダー | 未テスト |

## できること

- REST API で見える固定ページ、投稿、ブロックテンプレートなどを、1 件ずつファイルに保存します。
- メニュー、カテゴリー、タグ、メディアの一覧を JSON で保存します。
- アプリケーションパスワードを使うと、下書き、予約投稿、非公開ページも保存します。
- `diff` は、前回の保存後にサイトで変わった部分を表示します。何も書き込みません。

## 必要なもの

| 項目 | 必須 | 入手方法 |
| --- | --- | --- |
| Windows, macOS, Linux | はい | Windows 11 でテスト済み |
| Python 3.11+ | はい | `winget install Python.Python.3.13` |
| Git | はい | `winget install Git.Git` |
| WordPress 5.6+ | はい | REST API が有効であること（初期設定で有効）。メニューの保存には 5.9 以降が必要です。 |
| アプリケーションパスワード | 任意 | wp-admin → ユーザー → プロフィール → アプリケーションパスワード |

## クイックスタート

![4 つの手順：パスワード、取得、コミット、差分](images/steps.png)

1. GitHub に**非公開**リポジトリを作り、`wp_git_backup.py` をコピーします。
2. WordPress でアプリケーションパスワードを作成します。
3. 下のコマンドで `pull` を実行し、`content` フォルダーをコミットします。
4. 毎日保存するには、[`example/backup.yml`](example/backup.yml) を `.github/workflows/` に置き、記載された 3 つのシークレットを追加します。

## データを守る仕組み

- リクエストはすべて GET です。サイトを変更するコードは含まれていません。
- パスワードは HTTPS でのみ送信し、別のアドレスへのリダイレクトには従いません。
- サイト全体を読み終えてから書き込むため、エラーが起きても中途半端なバックアップは残りません。
- GitHub の例は、下書きが公開されないように、公開リポジトリでは停止します。

## コマンドライン

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## Claude Code、Codex などの AI ツールで使う

[`AGENTS.md`](AGENTS.md) に、AI が安全に作業するための手順があります。クローンしたフォルダーでツールを開き、次の文を貼り付けてください。

> AGENTS.md を読んで、まずシミュレーションを実行し、結果を説明してください。変更する前に必ず確認してください。

## ほかのツールとの比較

| ツール | サイトにインストールするもの |
|---|---|
| **WordPress Git Backup** | **なし** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | プラグイン |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | プラグイン、7.6 MB |

2026 年 12 月 30 日に確認。UpdraftPlus はデータベースとファイルを含むサイト全体をバックアップします。このツールが保存するのは固定ページ、投稿、メニューだけなので、完全なバックアップも続けてください。

## よくある質問

**古い版に戻せますか？** いいえ。Git で古いファイルを開き、文章をコピーして WordPress のエディターに貼り付けてください。

**画像も保存しますか？** いいえ、画像のアドレス一覧だけです。

**401 や 403 のエラーが出るのはなぜですか？** ユーザー名とパスワードを確認してください。サーバーやセキュリティプラグインが REST API を遮断していることもあります。

**公開リポジトリでも使えますか？** パスワードを使わない場合だけにしてください。使うと下書きや非公開ページも保存されます。

## その他の無料ツール

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ja.md): SD カードを 2 台のドライブにコピーし、全ファイルを検証
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ja.md): Lightroom Classic で露出とホワイトバランスを一括調整。自分の編集から学習
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ja.md): 書き出していない RAW 写真を見つけて別フォルダーへ移動
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ja.md): 納品済みの JPG 写真を約 3 分の 1 に縮小。元に戻せます
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ja.md): Android スマホの写真を USB で PC にコピーして検証
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ja.md): ADB で Android の不要アプリを無効化。root 不要、元に戻せます
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ja.md): root 化した LG webOS テレビのメモリを解放
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ja.md): 海外ラジオを PC で文字起こし。Claude 用 MCP サーバー付き

## 協力する

WordPress のバージョンと表示されたメッセージを [issue](../../issues) でお知らせください。パスワードや非公開の内容は絶対に投稿しないでください。

質問やアイデアは [Discussions](../../discussions) へどうぞ。

## ライセンス

[PolyForm Noncommercial 1.0.0](LICENSE)。 非商用利用は無料です。商用利用は事前に [issue](../../issues) でご連絡ください。 WordPress, GitHub とは関係のない独立したプロジェクトです。自己責任でご使用ください。

バナーの写真 2 点（[メイン写真](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/)、[親指を立てた手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)）は Pixabay のもので、[Pixabay コンテンツライセンス](https://pixabay.com/service/license-summary/)が適用されます。
