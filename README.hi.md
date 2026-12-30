# WordPress Git Backup: पेज, पोस्ट और मेन्यू बिना प्लगइन के Git में सेव करें

![WordPress Git Backup शब्दों के सामने काग़ज़ों के दो ऊँचे ढेर](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

WordPress Git Backup आपकी WordPress साइट का टेक्स्ट सादी फ़ाइलों में सेव करता है, ताकि Git दिखा सके कि क्या बदला, कब बदला और पहले क्या लिखा था। यह WordPress में पहले से मौजूद REST API इस्तेमाल करता है, इसलिए कोई प्लगइन नहीं लगाना पड़ता। यह आपकी साइट से सिर्फ़ पढ़ता है।

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-B4472A?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="टिप देकर सहयोग करें" height="46"></a>
</p>

**यही क्यों**

- **साइट पर कुछ इंस्टॉल नहीं**: WordPress में पहले से मौजूद REST API इस्तेमाल करता है
- **सिर्फ़ पढ़ता है**: आपकी साइट पर कभी कुछ नहीं लिखता
- **दिखाता है कि क्या बदला**: हर पेज एक टेक्स्ट फ़ाइल है, इसलिए Git हर बदली लाइन दिखाता है

> [!NOTE]
> **शुरुआती संस्करण (0.1)।** यह आपके टेक्स्ट का इतिहास है, पूरी साइट का बैकअप नहीं। डेटाबेस और फ़ाइलों का अपना सामान्य बैकअप भी रखें।

![डेमो: WordPress Git Backup](images/demo.gif)

## क्या-क्या जाँचा गया

| सेटअप | नतीजा |
| --- | --- |
| Docker में WordPress 7.2, ड्राफ़्ट समेत 123 पेज | 144 फ़ाइलें सेव हुईं। बदला हुआ पेज सही दिखाया गया। |
| बिना पासवर्ड | सिर्फ़ प्रकाशित सामग्री सेव हुई, जैसा होना चाहिए था |
| रोज़ चलने वाला GitHub Actions उदाहरण, शेयर्ड होस्टिंग, WooCommerce, पेज बिल्डर | जाँच नहीं हुई |

## यह क्या करता है

- REST API में दिखने वाले पेज, पोस्ट, ब्लॉक टेम्पलेट और दूसरी सामग्री को अलग-अलग फ़ाइलों में सेव करता है।
- मेन्यू, कैटेगरी, टैग और मीडिया की सूची JSON में सेव करता है।
- एप्लिकेशन पासवर्ड के साथ ड्राफ़्ट, शेड्यूल किए गए और निजी पेज भी सेव करता है।
- `diff` दिखाता है कि पिछली बार के बाद साइट पर क्या बदला, और कुछ नहीं लिखता।

## ज़रूरी चीज़ें

| क्या | ज़रूरी? | कहाँ से मिलेगा |
| --- | --- | --- |
| Windows, macOS, Linux | हाँ | Windows 11 पर जाँचा गया |
| Python 3.11+ | हाँ | `winget install Python.Python.3.13` |
| Git | हाँ | `winget install Git.Git` |
| WordPress 5.6+ | हाँ | REST API चालू हो, जो डिफ़ॉल्ट रूप से होता है। मेन्यू के लिए 5.9 या नया चाहिए। |
| एप्लिकेशन पासवर्ड | वैकल्पिक | wp-admin → Users → Profile → Application Passwords |

## जल्दी शुरू करें

![चार कदम: पासवर्ड, पुल, कमिट, डिफ़](images/steps.png)

1. GitHub पर एक **निजी** (private) रिपॉज़िटरी बनाएँ और उसमें `wp_git_backup.py` कॉपी करें।
2. WordPress में एप्लिकेशन पासवर्ड बनाएँ।
3. नीचे दिए तरीके से `pull` चलाएँ, फिर `content` फ़ोल्डर कमिट करें।
4. रोज़ की कॉपी के लिए [`example/backup.yml`](example/backup.yml) को `.github/workflows/` में रखें और उसमें बताए गए तीन सीक्रेट जोड़ें।

## आपका डेटा कैसे सुरक्षित रहता है

- हर रिक्वेस्ट GET है। टूल में ऐसा कोई कोड नहीं जो आपकी साइट बदल सके।
- पासवर्ड सिर्फ़ HTTPS से भेजा जाता है और किसी दूसरे पते के रीडायरेक्ट पर कभी नहीं जाता।
- लिखने से पहले पूरी साइट पढ़ी जाती है, इसलिए गड़बड़ी होने पर अधूरा बैकअप नहीं बचता।
- रिपॉज़िटरी सार्वजनिक हो तो GitHub वाला उदाहरण रुक जाता है, वरना ड्राफ़्ट सबको दिख जाते।

## कमांड लाइन

```powershell
git clone https://github.com/johhhnny-sins/wordpress-git-backup
cd wordpress-git-backup
$env:WP_URL = "https://example.com"
$env:WP_USER = "your-user-name"
$env:WP_APP_PASSWORD = Read-Host "Application password"
py wp_git_backup.py pull
py wp_git_backup.py diff
```

## Claude Code, Codex या किसी और AI CLI के साथ इस्तेमाल

[`AGENTS.md`](AGENTS.md) AI एजेंट को बताता है कि सुरक्षित तरीके से काम कैसे करना है। क्लोन किए गए फ़ोल्डर में अपना टूल खोलें और यह पेस्ट करें:

> AGENTS.md पढ़ो। पहले सिमुलेशन चलाओ, नतीजा समझाओ और कुछ भी बदलने से पहले मुझसे पूछो।

## दूसरे टूल से तुलना

| टूल | आपकी साइट पर क्या इंस्टॉल होता है |
|---|---|
| **WordPress Git Backup** | **कुछ नहीं** |
| [Content Version for Git](https://wordpress.org/plugins/content-version-for-git/) | एक प्लगइन |
| [UpdraftPlus 1.26.17](https://wordpress.org/plugins/updraftplus/) | एक प्लगइन, 7.6 MB |

30 दिसंबर 2026 को जाँचा गया। UpdraftPlus डेटाबेस और फ़ाइलों समेत पूरी साइट का बैकअप लेता है। यह टूल सिर्फ़ पेज, पोस्ट और मेन्यू सहेजता है, इसलिए पूरा बैकअप भी रखें।

## अक्सर पूछे जाने वाले सवाल

**क्या यह पुराना संस्करण वापस ला सकता है?** नहीं। Git में पुरानी फ़ाइल खोलें, टेक्स्ट कॉपी करें और WordPress एडिटर में पेस्ट करें।

**क्या यह तस्वीरें सेव करता है?** नहीं, सिर्फ़ उनके पतों की सूची।

**401 या 403 त्रुटि क्यों आती है?** यूज़र नेम और पासवर्ड जाँचें। कुछ होस्टिंग और सुरक्षा प्लगइन REST API को रोकते भी हैं।

**क्या सार्वजनिक रिपॉज़िटरी चल सकती है?** सिर्फ़ बिना पासवर्ड के। पासवर्ड के साथ ड्राफ़्ट और निजी पेज भी सेव होते हैं।

## और मुफ़्त टूल

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.hi.md): SD कार्ड को दो ड्राइव पर कॉपी करता है और हर फ़ाइल जाँचता है
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.hi.md): Lightroom Classic में एक साथ कई फ़ोटो का एक्सपोज़र और व्हाइट बैलेंस, आपकी अपनी एडिटिंग से सीखकर
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.hi.md): वे RAW फ़ोटो ढूँढता है जिन्हें आपने कभी एक्सपोर्ट नहीं किया और उन्हें अलग रखता है
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.hi.md): डिलीवर की गई JPG फ़ोटो को लगभग एक तिहाई आकार का बनाता है, वापस लाने की सुविधा के साथ
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.hi.md): Android फ़ोन की फ़ोटो USB से PC पर कॉपी करता है और जाँचता है
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.hi.md): ADB से Android के बेकार ऐप बंद करता है, बिना रूट, वापस चालू किए जा सकते हैं
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.hi.md): रूट किए हुए LG webOS टीवी की मेमोरी खाली करता है
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.hi.md): विदेशी रेडियो को आपके PC पर टेक्स्ट में बदलता है, Claude के लिए MCP सर्वर के साथ

## योगदान दें

[issue](../../issues) में WordPress का संस्करण और दिखा हुआ संदेश लिखें। अपना पासवर्ड या निजी सामग्री कभी पोस्ट न करें।

कोई सवाल या सुझाव है? [Discussions](../../discussions) में लिखें।

## लाइसेंस

[PolyForm Noncommercial 1.0.0](LICENSE)। गैर-व्यावसायिक उपयोग के लिए मुफ़्त। व्यावसायिक उपयोग के लिए पहले [issue](../../issues) में पूछें। यह स्वतंत्र प्रोजेक्ट है, WordPress, GitHub से इसका कोई संबंध नहीं। इस्तेमाल की ज़िम्मेदारी आपकी अपनी है।

बैनर की दोनों फ़ोटो ([मुख्य फ़ोटो](https://pixabay.com/photos/tax-finance-accounting-paper-7125350/), [अंगूठा दिखाता हाथ](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) Pixabay से ली गई हैं और उन पर [Pixabay का कंटेंट लाइसेंस](https://pixabay.com/service/license-summary/) लागू रहता है।
