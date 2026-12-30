# WordPress Git Backup : enregistrer pages, articles et menus dans Git, sans extension

![Deux hautes piles de papier devant les mots WordPress Git Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

WordPress Git Backup enregistre le texte de votre site WordPress dans de simples fichiers, et Git vous montre ce qui a changé, quand, et ce qui était écrit avant. L’outil utilise l’API REST déjà présente dans WordPress : aucune extension à installer. Il se contente de lire votre site.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Laisser un pourboire" height="46"></a>
</p>

**Pourquoi celui-ci**

- **Rien à installer sur votre site** : il utilise l’API REST déjà présente dans WordPress
- **Lecture seule** : il n’écrit jamais sur votre site
- **Montre ce qui a changé** : chaque page est un fichier texte, Git affiche donc chaque ligne modifiée

> [!NOTE]
> **Première version (0.1).** C’est un historique de vos textes, pas une sauvegarde complète du site. Gardez aussi votre sauvegarde habituelle de la base de données et des fichiers.

![Démonstration: WordPress Git Backup](images/demo.gif)

## Ce qui a été testé

| Configuration | Résultat |
| --- | --- |
| WordPress 7.2 sous Docker, 123 pages, brouillons compris | 144 fichiers enregistrés. Une page modifiée a été correctement signalée. |
| Sans mot de passe | Seul le contenu publié a été enregistré, comme prévu |
| L’exemple quotidien GitHub Actions, hébergement mutualisé, WooCommerce, constructeurs de pages | Non testé |

## Ce que fait l’outil

- Enregistre les pages, articles, modèles de blocs et autres types de contenu visibles dans l’API REST, un fichier par élément.
- Enregistre les menus, catégories, étiquettes et la liste des médias en JSON.
- Avec un mot de passe d’application, enregistre aussi les brouillons et les pages planifiées ou privées.
- `diff` montre ce qui a changé sur le site depuis la dernière fois, sans rien écrire.

## Prérequis et dépendances

| Élément | Obligatoire ? | Où le trouver |
| --- | --- | --- |
| Windows, macOS, Linux | Oui | Testé sous Windows 11 |
| Python 3.11+ | Oui | `winget install Python.Python.3.13` |
| Git | Oui | `winget install Git.Git` |
| WordPress 5.6+ | Oui | Avec l’API REST active, comme c’est le cas par défaut. Pour les menus : 5.9 ou plus récent. |
| Mot de passe d’application | Facultatif | wp-admin → Comptes → Profil → Mots de passe d’application |

## Démarrage rapide

![Quatre étapes : mot de passe, récupération, commit, différences](images/steps.png)

1. Créez un dépôt **privé** sur GitHub et copiez-y `wp_git_backup.py`.
2. Créez un mot de passe d’application dans WordPress.
3. Lancez `pull` comme indiqué ci-dessous, puis faites un commit du dossier `content`.
4. Pour une copie quotidienne, placez [`example/backup.yml`](example/backup.yml) dans `.github/workflows/` et ajoutez les trois secrets indiqués.

## Ce qui protège vos données

- Toutes les requêtes sont des GET. L’outil ne contient aucun code capable de modifier votre site.
- Il n’envoie le mot de passe qu’en HTTPS et ne suit jamais une redirection vers une autre adresse.
- Il lit tout le site avant d’écrire : une erreur ne laisse pas une sauvegarde à moitié faite.
- L’exemple GitHub s’arrête si le dépôt est public, car les brouillons deviendraient visibles.

## Ligne de commande

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## Utilisation avec Claude Code, Codex ou une autre IA en terminal

[`AGENTS.md`](AGENTS.md) explique à l’agent comment travailler sans risque. Ouvrez votre outil dans le dossier cloné et collez :

> Lis AGENTS.md. Lance la simulation, explique-moi le résultat et demande-moi avant toute modification.

## Comparaison avec d’autres outils

| Outil | Installé sur votre site |
|---|---|
| **WordPress Git Backup** | **Rien** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | Une extension |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | Une extension, 7,6 MB |

Vérifié le 30 décembre 2026. UpdraftPlus sauvegarde tout le site, avec la base de données et les fichiers. Cet outil n’enregistre que les pages, articles et menus : gardez aussi une sauvegarde complète.

## Questions fréquentes

**Peut-il rétablir une ancienne version ?** Non. Ouvrez l’ancien fichier dans Git, copiez le texte et collez-le dans l’éditeur WordPress.

**Enregistre-t-il les images ?** Non, seulement la liste de leurs adresses.

**Pourquoi une erreur 401 ou 403 ?** Vérifiez l’identifiant et le mot de passe. Certains hébergeurs et certaines extensions de sécurité bloquent l’API REST.

**Puis-je utiliser un dépôt public ?** Seulement sans mot de passe. Avec, les brouillons et les pages privées sont aussi enregistrés.

## D’autres outils gratuits

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.fr.md): Copie les cartes SD sur deux disques et vérifie chaque fichier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.fr.md): Exposition et balance des blancs par lot dans Lightroom Classic, apprises de vos propres retouches
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.fr.md): Trouve les photos RAW jamais exportées et les met de côté
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.fr.md): Réduit les photos JPG livrées à environ un tiers, avec annulation
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.fr.md): Copie les photos d’un téléphone Android vers un PC en USB, avec vérification
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.fr.md): Désactive les applications inutiles d’Android via ADB, sans root, réversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.fr.md): Libère de la mémoire sur un téléviseur LG webOS rooté
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.fr.md): Transforme la radio étrangère en texte sur votre PC, avec un serveur MCP pour Claude

## Contribuer

Ouvrez une [issue](../../issues) avec votre version de WordPress et le message obtenu. Ne publiez jamais votre mot de passe ni de contenu privé.

Une question ou une idée ? Écrivez dans [Discussions](../../discussions).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit pour un usage non commercial. Pour un usage commercial, demandez d’abord dans une [issue](../../issues). Projet indépendant, sans lien avec WordPress, GitHub. À utiliser à vos risques.

La bannière utilise deux photos de Pixabay ([photo principale](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/), [pouce levé](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), qui restent soumises à la [licence de contenu Pixabay](https://pixabay.com/service/license-summary/).
