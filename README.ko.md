# WordPress Git Backup: 페이지, 글, 메뉴를 플러그인 없이 Git에 저장

![WordPress Git Backup 글자 앞에 높이 쌓인 종이 두 묶음](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

WordPress Git Backup은 WordPress 사이트의 글을 일반 파일로 저장해, 무엇이 언제 바뀌었고 이전에는 어떤 내용이었는지 Git으로 볼 수 있게 해 줍니다. WordPress에 이미 있는 REST API를 사용하므로 플러그인을 설치할 필요가 없습니다. 사이트에서는 읽기만 합니다.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="팁 보내기" height="46"></a>
</p>

**이 도구를 고르는 이유**

- **사이트에 설치할 것이 없음**: WordPress에 이미 있는 REST API를 씁니다
- **읽기 전용**: 사이트에 아무것도 쓰지 않습니다
- **무엇이 바뀌었는지 보여 줌**: 페이지마다 텍스트 파일이라 Git이 수정된 줄을 보여 줍니다

> [!NOTE]
> **초기 버전(0.1)입니다.** 글의 변경 기록이지 사이트 전체 백업이 아닙니다. 평소 하던 데이터베이스와 파일 백업도 계속하세요.

![데모: WordPress Git Backup](images/demo.gif)

## 테스트한 환경

| 환경 | 결과 |
| --- | --- |
| Docker의 WordPress 7.2, 임시글을 포함한 123개 페이지 | 파일 144개를 저장했고, 바뀐 페이지도 정확히 표시했습니다. |
| 비밀번호 없이 | 예상대로 공개된 내용만 저장됨 |
| 매일 실행하는 GitHub Actions 예제, 공유 호스팅, WooCommerce, 페이지 빌더 | 테스트하지 않음 |

## 하는 일

- REST API에서 보이는 페이지, 글, 블록 템플릿과 그 밖의 콘텐츠를 항목마다 파일 하나로 저장합니다.
- 메뉴, 카테고리, 태그, 미디어 목록을 JSON으로 저장합니다.
- 애플리케이션 비밀번호를 쓰면 임시글, 예약 글, 비공개 페이지도 저장합니다.
- `diff`는 마지막 저장 이후 사이트에서 바뀐 내용을 보여 주며 아무것도 쓰지 않습니다.

## 필요한 것

| 항목 | 필수 여부 | 구하는 방법 |
| --- | --- | --- |
| Windows, macOS, Linux | 필수 | Windows 11에서 테스트함 |
| Python 3.11+ | 필수 | `winget install Python.Python.3.13` |
| Git | 필수 | `winget install Git.Git` |
| WordPress 5.6+ | 필수 | REST API가 켜져 있어야 합니다(기본값). 메뉴 저장에는 5.9 이상이 필요합니다. |
| 애플리케이션 비밀번호 | 선택 | wp-admin → 사용자 → 프로필 → 애플리케이션 비밀번호 |

## 빠른 시작

![네 단계: 비밀번호, 가져오기, 커밋, 비교](images/steps.png)

1. GitHub에 **비공개** 저장소를 만들고 `wp_git_backup.py`를 복사해 넣습니다.
2. WordPress에서 애플리케이션 비밀번호를 만듭니다.
3. 아래처럼 `pull`을 실행한 뒤 `content` 폴더를 커밋합니다.
4. 매일 저장하려면 [`example/backup.yml`](example/backup.yml)을 `.github/workflows/`에 넣고, 파일에 적힌 시크릿 세 개를 추가합니다.

## 데이터를 보호하는 방법

- 모든 요청은 GET입니다. 사이트를 바꿀 수 있는 코드가 없습니다.
- 비밀번호는 HTTPS로만 보내며, 다른 주소로 가는 리디렉션은 따라가지 않습니다.
- 사이트 전체를 읽은 뒤에 쓰므로 오류가 나도 반쪽짜리 백업이 남지 않습니다.
- GitHub 예제는 저장소가 공개 상태이면 멈춥니다. 임시글이 공개될 수 있기 때문입니다.

## 명령줄

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## Claude Code, Codex 등 AI 명령줄 도구와 함께 사용

[`AGENTS.md`](AGENTS.md)에 AI가 안전하게 작업하는 방법이 적혀 있습니다. 복제한 폴더에서 도구를 열고 다음을 붙여 넣으세요.

> AGENTS.md를 읽고 시뮬레이션을 실행한 뒤 결과를 설명해 줘. 무엇이든 바꾸기 전에 먼저 나에게 물어봐.

## 다른 도구와 비교

| 도구 | 사이트에 설치되는 것 |
|---|---|
| **WordPress Git Backup** | **없음** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | 플러그인 |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | 플러그인, 7.6 MB |

2026년 12월 30일에 확인했습니다. UpdraftPlus는 데이터베이스와 파일을 포함해 사이트 전체를 백업합니다. 이 도구는 페이지, 글, 메뉴만 저장하므로 전체 백업도 함께 유지하세요.

## 자주 묻는 질문

**이전 버전으로 되돌릴 수 있나요?** 아니요. Git에서 이전 파일을 열어 글을 복사한 뒤 WordPress 편집기에 붙여 넣으세요.

**이미지도 저장하나요?** 아니요, 이미지 주소 목록만 저장합니다.

**401이나 403 오류가 나는 이유는 무엇인가요?** 사용자 이름과 비밀번호를 확인하세요. 일부 호스팅과 보안 플러그인은 REST API를 막기도 합니다.

**공개 저장소를 써도 되나요?** 비밀번호를 쓰지 않을 때만 가능합니다. 비밀번호를 쓰면 임시글과 비공개 페이지도 저장됩니다.

## 다른 무료 도구

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ko.md): SD 카드를 두 드라이브에 복사하고 모든 파일을 검증
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ko.md): Lightroom Classic에서 노출과 화이트 밸런스를 일괄 보정, 내 편집에서 학습
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ko.md): 내보내지 않은 RAW 사진을 찾아 따로 옮기기
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ko.md): 납품한 JPG 사진을 약 3분의 1 크기로 축소, 되돌리기 가능
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ko.md): Android 휴대폰 사진을 USB로 PC에 복사하고 검증
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ko.md): ADB로 Android 불필요한 앱 비활성화, 루팅 불필요, 되돌리기 가능
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ko.md): 루팅된 LG webOS TV의 메모리 확보
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ko.md): 외국 라디오를 PC에서 텍스트로 변환, Claude용 MCP 서버 포함

## 기여하기

WordPress 버전과 표시된 메시지를 [issue](../../issues)로 알려 주세요. 비밀번호나 비공개 내용은 절대 올리지 마세요.

질문이나 아이디어는 [Discussions](../../discussions)에 남겨 주세요.

## 라이선스

[PolyForm Noncommercial 1.0.0](LICENSE). 비상업적 사용은 무료입니다. 상업적으로 사용하려면 먼저 [issue](../../issues)로 문의해 주세요. WordPress, GitHub와(과) 관련 없는 독립 프로젝트입니다. 사용에 따른 책임은 사용자에게 있습니다.

배너에 쓰인 사진 두 장([메인 사진](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/), [엄지를 든 손](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/))은 Pixabay에서 가져왔으며 [Pixabay 콘텐츠 라이선스](https://pixabay.com/service/license-summary/)가 적용됩니다.
