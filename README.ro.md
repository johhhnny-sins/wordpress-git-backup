# WordPress Git Backup: salvează paginile, articolele și meniurile în Git, fără plugin

![Două teancuri înalte de hârtii, în fața cuvintelor WordPress Git Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

WordPress Git Backup salvează textul site-ului tău WordPress ca fișiere simple, iar Git îți arată ce s-a schimbat, când și ce scria înainte. Folosește API-ul REST pe care WordPress îl are deja, deci nu instalezi niciun plugin. Doar citește de pe site.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Lasă un bacșiș" height="46"></a>
</p>

**De ce asta**

- **Nimic de instalat pe site**: folosește REST API, care există deja în WordPress
- **Doar citește**: nu scrie niciodată pe site
- **Arată ce s-a schimbat**: fiecare pagină e un fișier text, iar Git arată fiecare rând modificat

> [!NOTE]
> **Versiune timpurie (0.1).** E un istoric al textelor, nu un backup complet al site-ului. Păstrează și backupul obișnuit, cu baza de date și fișierele.

![Demo: WordPress Git Backup](images/demo.gif)

## Ce s-a testat

| Configurație | Rezultat |
| --- | --- |
| WordPress 7.2 în Docker, 123 de pagini, cu tot cu ciorne | 144 de fișiere salvate. O pagină modificată a fost arătată corect. |
| Fără parolă | S-a salvat doar conținutul publicat, așa cum trebuia |
| Exemplul zilnic cu GitHub Actions, găzduire partajată, WooCommerce, constructori de pagini | Netestate |

## Ce face

- Salvează paginile, articolele, șabloanele de blocuri și celelalte tipuri de conținut vizibile în API-ul REST, fiecare în fișierul lui.
- Salvează meniurile, categoriile, etichetele și lista media în format JSON.
- Cu o parolă de aplicație salvează și ciornele, paginile programate și cele private.
- `diff` arată ce s-a schimbat pe site de la ultima salvare, fără să scrie nimic.

## Cerințe și dependențe

| Ce | Obligatoriu? | De unde îl iei |
| --- | --- | --- |
| Windows, macOS, Linux | Da | Testat pe Windows 11 |
| Python 3.11+ | Da | `winget install Python.Python.3.13` |
| Git | Da | `winget install Git.Git` |
| WordPress 5.6+ | Da | Cu API-ul REST pornit, cum e implicit. Pentru meniuri: 5.9 sau mai nou. |
| Parolă de aplicație | Opțional | wp-admin → Utilizatori → Profil → Parole pentru aplicații |

## Pornire rapidă

![Patru pași: parolă, salvare, commit, diferențe](images/steps.png)

1. Creează un repo **privat** pe GitHub și copiază în el `wp_git_backup.py`.
2. Creează o parolă de aplicație în WordPress.
3. Rulează `pull` ca mai jos, apoi fă commit la folderul `content`.
4. Pentru o copie zilnică, pune [`example/backup.yml`](example/backup.yml) în `.github/workflows/` și adaugă cele trei secrete numite în el.

## Ce îți protejează datele

- Toate cererile sunt GET. Unealta nu are niciun cod care să îți poată schimba site-ul.
- Trimite parola doar prin HTTPS și nu urmează niciodată o redirecționare spre altă adresă.
- Citește tot site-ul înainte să scrie, deci o eroare nu lasă un backup pe jumătate.
- Exemplul pentru GitHub se oprește dacă repo-ul e public, fiindcă s-ar vedea ciornele.

## Linia de comandă

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## Folosire cu Claude Code, Codex sau alt AI din terminal

[`AGENTS.md`](AGENTS.md) îi spune agentului cum să lucreze în siguranță. Deschide unealta în folderul clonat și lipește:

> Citește AGENTS.md. Rulează simularea, explică-mi rezultatul și întreabă-mă înainte să schimbi ceva.

## Față de alte programe

| Unealtă | Ce se instalează pe site |
|---|---|
| **WordPress Git Backup** | **Nimic** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | Un plugin |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | Un plugin, 7,6 MB |

Verificat pe 30 decembrie 2026. UpdraftPlus salvează tot site-ul, cu baza de date și fișierele. Unealta aceasta păstrează doar paginile, articolele și meniurile, deci ai nevoie și de un backup complet.

## Întrebări frecvente

**Poate pune la loc o versiune veche?** Nu. Deschizi fișierul vechi în Git, copiezi textul și îl lipești în editorul WordPress.

**Salvează și pozele?** Nu, doar lista cu adresele lor.

**De ce primesc eroarea 401 sau 403?** Verifică numele de utilizator și parola. Unele firme de găzduire și pluginuri de securitate blochează API-ul REST.

**Pot folosi un repo public?** Doar fără parolă. Cu parolă se salvează și ciornele, și paginile private.

## Alte unelte gratuite

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ro.md): Copiază cardurile SD pe două discuri și verifică fiecare fișier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ro.md): Expunere și temperatură de culoare în serie în Lightroom Classic, învățate din editările tale
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ro.md): Găsește pozele RAW pe care nu le-ai exportat și le mută separat
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ro.md): Face pozele JPG livrate de vreo trei ori mai mici, cu anulare
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ro.md): Copiază pozele de pe un telefon Android pe PC prin USB, cu verificare
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ro.md): Oprește aplicațiile inutile de pe Android prin ADB, fără root, reversibil
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ro.md): Eliberează memorie pe un televizor LG webOS cu root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ro.md): Transformă radioul străin în text pe PC-ul tău, cu server MCP pentru Claude

## Contribuie

Deschide un [issue](../../issues) cu versiunea de WordPress și mesajul primit. Nu publica niciodată parola sau conținut privat.

Ai o întrebare sau o idee? Scrie în [Discussions](../../discussions).

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit pentru folosire necomercială. Pentru folosire comercială, anunță întâi printr-un [issue](../../issues). Proiect independent, fără legătură cu WordPress, GitHub. Îl folosești pe propria răspundere.

Bannerul folosește două poze de pe Pixabay ([poza principală](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/), [mâna cu degetul mare ridicat](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), care rămân sub [licența Pixabay](https://pixabay.com/service/license-summary/).
