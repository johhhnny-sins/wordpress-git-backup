<div dir="rtl">

# أداة WordPress Git Backup: حفظ الصفحات والمقالات والقوائم في Git دون إضافة

![كومتان عاليتان من الورق أمام عبارة WordPress Git Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

تحفظ أداة WordPress Git Backup نصوص موقعك على WordPress في ملفات عادية، فيُظهر لك Git ما الذي تغيّر ومتى وما كان مكتوبًا من قبل. تستخدم واجهة REST API الموجودة أصلًا في WordPress، فلا حاجة إلى تثبيت أي إضافة. وهي تقرأ من موقعك فقط.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="اترك إكرامية" height="46"></a>
</p>

**لماذا هذه الأداة**

- **لا شيء يُثبَّت على موقعك**: تستخدم واجهة REST API الموجودة في WordPress
- **للقراءة فقط**: لا تكتب شيئًا على موقعك أبدًا
- **تُظهر ما تغيّر**: كل صفحة ملف نصي، فيعرض Git كل سطر معدّل

> **إصدار مبكر (0.1).** هذا سجل لنصوصك وليس نسخة احتياطية كاملة للموقع. احتفظ أيضًا بنسختك المعتادة من قاعدة البيانات والملفات.

![عرض توضيحي: WordPress Git Backup](images/demo.gif)

## ما الذي جرى اختباره

| البيئة | النتيجة |
| --- | --- |
| نظام WordPress 7.2 داخل Docker، 123 صفحة مع المسودات | حُفظ 144 ملفًا، وظهرت الصفحة المعدّلة بشكل صحيح. |
| دون كلمة مرور | حُفظ المحتوى المنشور فقط كما هو متوقع |
| مثال GitHub Actions اليومي والاستضافة المشتركة وWooCommerce وأدوات بناء الصفحات | لم تُختبر |

## ماذا تفعل الأداة

- تحفظ الصفحات والمقالات وقوالب المكوّنات وأنواع المحتوى الأخرى الظاهرة في REST API، كل عنصر في ملف.
- تحفظ القوائم والتصنيفات والوسوم وقائمة الوسائط بصيغة JSON.
- مع كلمة مرور التطبيق تحفظ أيضًا المسودات والصفحات المجدولة والخاصة.
- يعرض الأمر `diff` ما تغيّر في الموقع منذ آخر حفظ دون كتابة أي شيء.

## المتطلبات والاعتماديات

| العنصر | ضروري؟ | كيف تحصل عليه |
| --- | --- | --- |
| Windows, macOS, Linux | نعم | جرى الاختبار على Windows 11 |
| لغة Python 3.11+ | نعم | `winget install Python.Python.3.13` |
| برنامج Git | نعم | `winget install Git.Git` |
| نظام WordPress 5.6+ | نعم | مع تفعيل REST API، وهو مفعّل افتراضيًا. يتطلب حفظ القوائم الإصدار 5.9 أو أحدث. |
| كلمة مرور التطبيق | اختياري | wp-admin ← Users ← Profile ← Application Passwords |

## البدء السريع

![أربع خطوات: كلمة المرور ثم السحب ثم الحفظ في Git ثم المقارنة](images/steps.png)

1. أنشئ مستودعًا **خاصًا** على GitHub وانسخ إليه الملف `wp_git_backup.py`.
2. أنشئ كلمة مرور تطبيق في WordPress.
3. شغّل `pull` كما هو موضح أدناه، ثم احفظ المجلد `content` في Git بأمر commit.
4. للحصول على نسخة يومية ضع [`example/backup.yml`](example/backup.yml) في `.github/workflows/` وأضف الأسرار الثلاثة المذكورة فيه.

## كيف تُحمى بياناتك

- كل الطلبات من نوع GET، ولا تحتوي الأداة على أي شيفرة يمكنها تغيير موقعك.
- تُرسل كلمة المرور عبر HTTPS فقط، ولا تتبع الأداة أي إعادة توجيه إلى عنوان آخر.
- تقرأ الموقع كله قبل الكتابة، فلا يترك الخطأ نسخة ناقصة.
- يتوقف مثال GitHub إذا كان المستودع عامًا، حتى لا تصبح المسودات مرئية للجميع.

## سطر الأوامر

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

</div>

## الاستخدام مع Claude Code أو Codex أو أداة ذكاء اصطناعي أخرى

يشرح الملف [`AGENTS.md`](AGENTS.md) للوكيل كيف يعمل بأمان. افتح أداتك داخل المجلد المستنسخ والصق ما يلي:

> اقرأ الملف AGENTS.md. شغّل المحاكاة واشرح لي النتيجة، واسألني قبل أن تغيّر أي شيء.

## مقارنة بأدوات أخرى

| الأداة | ما يُثبَّت على موقعك |
|---|---|
| **WordPress Git Backup** | **لا شيء** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | إضافة |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | إضافة، 7.6 MB |

جرى التحقق في 30 ديسمبر 2026. تنسخ UpdraftPlus الموقع كاملًا بقاعدة بياناته وملفاته. تحفظ هذه الأداة الصفحات والمقالات والقوائم فقط، لذا احتفظ بنسخة كاملة أيضًا.

## الأسئلة الشائعة

**هل يمكنها استعادة نسخة قديمة؟** لا. افتح الملف القديم في Git وانسخ النص والصقه في محرر WordPress.

**هل تحفظ الصور؟** لا، تحفظ قائمة بعناوينها فقط.

**لماذا يظهر الخطأ 401 أو 403؟** تحقق من اسم المستخدم وكلمة المرور. كما أن بعض شركات الاستضافة وإضافات الأمان تحجب REST API.

**هل يمكنني استخدام مستودع عام؟** فقط دون كلمة مرور، لأن استخدامها يحفظ المسودات والصفحات الخاصة أيضًا.

## المزيد من الأدوات المجانية

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ar.md): نسخ بطاقات SD إلى قرصين والتحقق من كل ملف
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ar.md): ضبط التعريض وتوازن اللون الأبيض دفعة واحدة في Lightroom Classic، بالتعلّم من تعديلاتك
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ar.md): العثور على صور RAW التي لم تصدّرها ونقلها إلى مجلد منفصل
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ar.md): تصغير صور JPG المسلَّمة إلى نحو الثلث، مع إمكانية التراجع
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ar.md): نسخ الصور من هاتف Android إلى الحاسوب عبر USB مع التحقق منها
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ar.md): تعطيل تطبيقات Android غير الضرورية عبر ADB، دون روت وقابل للتراجع
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ar.md): تحرير الذاكرة على تلفاز LG webOS يعمل بصلاحيات الروت
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ar.md): تحويل الإذاعات الأجنبية إلى نص على حاسوبك، مع خادم MCP لـ Claude

## المساهمة

افتح [issue](../../issues) واذكر إصدار WordPress والرسالة التي ظهرت. لا تنشر أبدًا كلمة المرور أو محتوى خاصًا.

لديك سؤال أو فكرة؟ اكتب في [Discussions](../../discussions).

## الترخيص

رخصة [PolyForm Noncommercial 1.0.0](LICENSE). مجاني للاستخدام غير التجاري. للاستخدام التجاري، اسأل أولًا عبر [issue](../../issues). مشروع مستقل لا علاقة له بـ WordPress, GitHub. الاستخدام على مسؤوليتك.

صورتا اللافتة ([الصورة الرئيسية](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/) و[يد بإبهام مرفوع](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) من Pixabay، وتبقيان خاضعتين لـ[رخصة محتوى Pixabay](https://pixabay.com/service/license-summary/).

</div>
