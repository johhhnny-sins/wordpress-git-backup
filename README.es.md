# WordPress Git Backup: guarda páginas, entradas y menús en Git, sin plugin

![Dos pilas altas de papel delante de las palabras WordPress Git Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

WordPress Git Backup guarda el texto de tu sitio WordPress en archivos sencillos, y Git te muestra qué cambió, cuándo y qué decía antes. Usa la API REST que WordPress ya incluye, así que no hay que instalar ningún plugin. Solo lee de tu sitio.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Deja una propina" height="46"></a>
</p>

**Por qué esta**

- **Nada que instalar en tu sitio**: usa la REST API que WordPress ya incluye
- **Solo lee**: nunca escribe en tu sitio
- **Muestra qué cambió**: cada página es un archivo de texto y Git enseña cada línea editada

> [!NOTE]
> **Versión inicial (0.1).** Es un historial de tus textos, no una copia completa del sitio. Mantén también tu copia habitual de la base de datos y los archivos.

![Demostración: WordPress Git Backup](images/demo.gif)

## Qué se ha probado

| Configuración | Resultado |
| --- | --- |
| WordPress 7.2 en Docker, 123 páginas, borradores incluidos | 144 archivos guardados. Una página modificada se mostró correctamente. |
| Sin contraseña | Solo se guardó el contenido publicado, como se esperaba |
| El ejemplo diario de GitHub Actions, alojamiento compartido, WooCommerce, maquetadores | Sin probar |

## Qué hace

- Guarda páginas, entradas, plantillas de bloques y otros tipos de contenido visibles en la API REST, cada uno en su archivo.
- Guarda los menús, las categorías, las etiquetas y la lista de medios en JSON.
- Con una contraseña de aplicación guarda también borradores y páginas programadas y privadas.
- `diff` muestra qué cambió en el sitio desde la última vez, sin escribir nada.

## Requisitos y dependencias

| Qué | ¿Obligatorio? | Cómo conseguirlo |
| --- | --- | --- |
| Windows, macOS, Linux | Sí | Probado en Windows 11 |
| Python 3.11+ | Sí | `winget install Python.Python.3.13` |
| Git | Sí | `winget install Git.Git` |
| WordPress 5.6+ | Sí | Con la API REST activa, como viene por defecto. Para los menús, 5.9 o posterior. |
| Contraseña de aplicación | Opcional | wp-admin → Usuarios → Perfil → Contraseñas de aplicación |

## Inicio rápido

![Cuatro pasos: contraseña, descarga, commit y diferencias](images/steps.png)

1. Crea un repositorio **privado** en GitHub y copia en él `wp_git_backup.py`.
2. Crea una contraseña de aplicación en WordPress.
3. Ejecuta `pull` como se indica abajo y haz commit de la carpeta `content`.
4. Para una copia diaria, pon [`example/backup.yml`](example/backup.yml) en `.github/workflows/` y añade los tres secretos que indica.

## Qué protege tus datos

- Todas las peticiones son GET. La herramienta no tiene código que pueda cambiar tu sitio.
- Envía la contraseña solo por HTTPS y nunca sigue una redirección a otra dirección.
- Lee todo el sitio antes de escribir, así que un error no deja la copia a medias.
- El ejemplo de GitHub se detiene si el repositorio es público, porque los borradores quedarían a la vista.

## Línea de comandos

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## Úsalo con Claude Code, Codex u otra IA de terminal

[`AGENTS.md`](AGENTS.md) le indica al agente cómo trabajar de forma segura. Abre tu herramienta en la carpeta clonada y pega:

> Lee AGENTS.md. Ejecuta la simulación, explícame el resultado y pregúntame antes de cambiar nada.

## Comparación con otras herramientas

| Herramienta | Qué se instala en tu sitio |
|---|---|
| **WordPress Git Backup** | **Nada** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | Un plugin |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | Un plugin, 7,6 MB |

Comprobado el 30 de diciembre de 2026. UpdraftPlus copia todo el sitio, con la base de datos y los archivos. Esta herramienta guarda solo páginas, entradas y menús, así que conserva también una copia completa.

## Preguntas frecuentes

**¿Puede restaurar una versión antigua?** No. Abre el archivo antiguo en Git, copia el texto y pégalo en el editor de WordPress.

**¿Guarda las imágenes?** No, solo la lista con sus direcciones.

**¿Por qué aparece el error 401 o 403?** Comprueba el usuario y la contraseña. Algunos alojamientos y plugins de seguridad bloquean la API REST.

**¿Puedo usar un repositorio público?** Solo sin contraseña. Con ella se guardan también los borradores y las páginas privadas.

## Más herramientas gratuitas

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.es.md): Copia tarjetas SD a dos discos y verifica cada archivo
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.es.md): Exposición y balance de blancos por lotes en Lightroom Classic, aprendidos de tus propias ediciones
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.es.md): Encuentra las fotos RAW que nunca exportaste y las aparta
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.es.md): Reduce las fotos JPG entregadas a cerca de un tercio, con opción de deshacer
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.es.md): Copia fotos de un móvil Android al PC por USB, con verificación
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.es.md): Desactiva el bloatware de Android por ADB, sin root y reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.es.md): Libera memoria en un televisor LG webOS con root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.es.md): Convierte la radio extranjera en texto en tu PC, con un servidor MCP para Claude

## Contribuir

Abre un [issue](../../issues) con tu versión de WordPress y el mensaje que apareció. No publiques nunca tu contraseña ni contenido privado.

¿Tienes una pregunta o una idea? Escríbela en [Discussions](../../discussions).

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE). Gratis para uso no comercial. Para uso comercial, pregunta antes en un [issue](../../issues). Proyecto independiente, sin relación con WordPress, GitHub. Úsalo bajo tu propia responsabilidad.

El banner usa dos fotos de Pixabay ([foto principal](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/), [pulgar hacia arriba](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), que siguen sujetas a la [licencia de contenido de Pixabay](https://pixabay.com/service/license-summary/).
