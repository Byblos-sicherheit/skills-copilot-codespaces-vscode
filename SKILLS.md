# كل المهارات والإضافات (Byblos)

آخر تحديث: 30.11.2026. هالملف هو "الرابط الواحد" لكل المهارات. أي مهارة جديدة بتنضاف هون بعد فحصها.

## كيف بتنحفظ المهارات (دائماً)

- **الإضافات (Plugins):** مكتوبة بملف `.claude/settings.json`. لما تفتح Claude Code بهالمستودع، بيعرض عليك يثبّتها تلقائياً.
- **المهارات الخاصة:** موجودة بمجلد `.claude/skills/` بهالمستودع، وبتشتغل لحالها بأي جلسة فيها هالمستودع.
- **على جهازك:** افتح Claude Code من داخل مجلد هالمستودع، أو انسخ المجلد `.claude/skills/<اسم المهارة>` لـ `~/.claude/skills/`.

## الإضافات المثبّتة والمفحوصة

| الإضافة | شو بتعمل | المصدر على GitHub | الترخيص |
|---|---|---|---|
| claude-code-setup | اقتراحات لإعداد Claude Code (hooks، أتمتة) – من Anthropic | https://github.com/anthropics/claude-plugins-official | Apache-2.0 |
| unslop-anything (Unslopovich) | بيخلّي النصوص طبيعية وأقل "روبوتية" | https://github.com/erkamyaman/unslopovich | MIT |
| tokeneconomizer | بيوفّر استهلاك التوكنز – من Microsoft | https://github.com/microsoft/TokenEconomizer | MIT |
| rea-video | تحليل فيديو مشهد بمشهد وطريقة إعادة صنعه | https://github.com/JuneYaooo/rea-video | Apache-2.0 |
| replica-skill | تحليل تطبيق وبناء نسخة خاصة فيك | https://github.com/Jakeschincariol/replica-skill | MIT |
| 100x-engineer (100x Engineer Skill) | بيخلّي الوكيل يثبت إنو الكود شغّال: يعيد الخطأ، يصلّحه، يفحص، مراجع مستقل، تقرير بصور `.100x/REPORT.html`. بيحتاج أداة `100x` (npm، إصدار 0.2.1 مع Checksum) | https://github.com/DeadInternetStudios/100x-engineer-skill | MIT |
| superpowers | طريقة شغل كاملة للبرمجة: عصف أفكار، خطة، اختبارات أول (TDD)، تصحيح أخطاء منهجي، مراجعة | https://github.com/obra/superpowers | MIT |
| mattpocock-skills | مهارات مهندس حقيقي: تشخيص الأخطاء، TDD، تحويل الفكرة لمواصفات ومهام، تحسين البنية | https://github.com/mattpocock/skills | MIT |
| andrej-karpathy-skills | قواعد بتخلّي Claude يفكّر قبل ما يكتب، يبسّط، ويغيّر بس اللازم | https://github.com/multica-ai/andrej-karpathy-skills | MIT |
| launch-readiness (مهارة Byblos) | فحص قبل الإطلاق: الأسرار، لوحة الإدارة، حد محاولات الدخول، رسائل الخطأ، تسجيل خروج إجباري، والـ 15 مفهوم (متى بتحتاج كل واحد) | مكتوبة بهالمستودع، مبنية على OWASP | — |
| app-store-launch (مهارة Byblos) | تطبيق آيفون وأندرويد للمتجر: Expo + Supabase + فحص مراجعة Apple + اختبار Google (12 مختبر، 14 يوم) | مكتوبة بهالمستودع، مبنية على شروط Apple و Google و Expo | — |
| website-rebuilder (مهارة) | بيلاقي مواقع قديمة لشركات وبيبنيلها نموذج جديد + صورة قبل/بعد + بطاقة عرض | https://github.com/pantheonmarketing/claude-website-rebuilder | MIT |
| expo (من شركة Expo الرسمية) | تطبيق آيفون وأندرويد من أي لابتوب (حتى ويندوز): 23 مهارة (Expo Go، Router، EAS Build، رفع على App Store/Google Play) | https://github.com/expo/skills | MIT |
| web-performance-audit (مهارة Byblos) | بيقيس سرعة تحميل الموقع ويقترح تحسينات (صور، خطوط، كاش، JavaScript)، وما بيعدّل قبل موافقتك + تقرير قبل/بعد | مكتوبة بهالمستودع، مبنية على Google web.dev و MDN | — |

**على جهازك بس (مش بالسحابة):**
- Claude Mem: https://github.com/thedotmack/claude-mem (Apache-2.0)
- Orca: https://orca.dev (تطبيق سطح مكتب)

**ما انصح فيها (مفحوصة ومرفوضة):**
- RuView: مراقبة الناس من ورا الحيطان، وفيها مشاكل قانونية.
- freellmapi: بتبعت كل بياناتك لطرف تالت.
- BLA: ما إلها فايدة إلك.
- jailbreak-every-ai: لكسر حماية برامج الذكاء الاصطناعي. ممنوع بشروط الاستخدام وبيعرّض حساباتك للإيقاف.
- Kapso (ربط واتساب): محادثات الزباين بتمرق من سيرفراتهم، وبتحتاج عقد معالجة بيانات (DSGVO)، والمستودعات بلا ترخيص.
- Bland (Claude بيتصل فيك): خدمة أمريكية مدفوعة، والبيانات بتطلع برا أوروبا. البديل: إشعارات تطبيق Claude.
- "حزمة الإطلاق الآمن" المدفوعة (49 ر.س) واشتراك النشرة على واتساب: ما منشتري ولا منشترك. كل اللي فيها موجود مجاناً هون.

- REA (Reverse Engineer Anything): بيفكّك برامج وتطبيقات لغيرك لمستوى الكود الثنائي. فك برامج الغير ممكن يخالف شروط الاستخدام وحقوق النشر، وبينزّل أدوات كبيرة (Ghidra/Hopper). لتحليل تطبيقات عندك replica-skill.

**موجودة أصلاً:**
- ECC (Everything Claude Code): https://github.com/affaan-m/ECC (MIT). مركّبة ومستعملة بـ Byblos-CRM (الوكلاء والقواعد وحماية GateGuard). تركيبها مرة تانية بيكرّر الـ hooks.

**على جهازك بس، وبشروط:**
- Freefall (تتحكّم بالكمبيوتر بصوتك): https://github.com/walidboulanouar/freefall (MIT). نظيف، بس بيبعت صورة الشاشة وصوتك لمزوّد الذكاء الاصطناعي (OpenAI/Anthropic/Google). شاشتك فيها بيانات زباين، فلازم موديل محلي (Ollama) أو ما تستعمله على جهاز الـ CRM. التثبيت `curl | sh` ممنوع عنا، استعمل ملف التنزيل من صفحة Releases.
- OpenJarvis (Stanford): https://github.com/open-jarvis/OpenJarvis (Apache-2.0). الإحصائيات مطفية افتراضياً. بس التثبيت بـ `curl | bash` ممنوع عنا، وربط Gmail بيعطيه بريدك. جرّبه بحساب تجريبي وموديل محلي بس، مش ببريد الشركة.
- mobile-mcp: https://github.com/mobile-next/mobile-mcp (Apache-2.0). بيخلّي Claude يجرّب التطبيق بالمحاكي. فيه تتبّع مفعّل افتراضياً، فلازم دايماً `MOBILEMCP_DISABLE_TELEMETRY=1`. بيحتاج محاكي على جهازك (مش بالسحابة).

**مفحوصة وآمنة، بس مش لازمة هلأ (منركّبها وقت الحاجة):**
- Astryx (Meta): https://github.com/meta/astryx (MIT). مكتبة تصميم (150+ مكوّن، React 19). مفيدة لما نبني موقع أو تطبيق ويب جديد بـ React. الـ CRM مبني بـ Streamlit، فما بتنفع فيه. ما في تتبّع.
- mobile-agent-testers: https://github.com/pierridotite/mobile-agent-testers (MIT، عمره أيام). 20 مختبر AI على موبايلات وهمية بـ GitHub Actions. بيحتاج تطبيق موبايل جاهز (ما عنا هلأ)، ومستودع عام عشان المجاني، ومفتاح Claude كـ Secret، وبيكلّف تقريباً 0.14–0.56$ لكل موبايل. منرجعله لما يصير عنا تطبيق.
- NOCA (NVIDIA): https://github.com/NVIDIA/NOCA (Apache-2.0). أداة بحث تجريبية عن أمان الـ Agents اللي بتتحكّم بالكمبيوتر. بتحتاج أجهزة وهمية (VMs) و Sandbox. مش للاستعمال اليومي بالشركة.
- wacrm: https://github.com/ArnasDon/wacrm (MIT). تطبيق CRM كامل لواتساب، مش مهارة. محادثات الزباين بتمرق من Meta و Supabase وممكن OpenAI/Groq، يعني بدها عقد معالجة بيانات (DSGVO). عندك Byblos-CRM أصلاً.
- rust-anything: https://github.com/erkamyaman/rust-anything (MIT، بلا تتبّع). بيحوّل برامج للغة Rust. ما بتلزم Byblos.
- mcp-read-website-fast: https://github.com/just-every/mcp-read-website-fast (MIT). بيخلّي Claude يقرأ مواقع. Claude بيعرف يقرأ مواقع لحاله، والمواقع الممنوعة بالسحابة بتضل ممنوعة معه.
- أدوات فحص السيارات (OBD-II): OBDium https://github.com/provrb/obdium (GPL-3.0، فيه MCP)، DDT4ALL https://github.com/cedricp/ddt4all (GPL-3.0)، autodiag https://github.com/autodiag2/autodiag (AGPL-3.0، فيه محاكي ELM327)، pyobd https://github.com/barracuda-fsh/pyobd (GPL-2.0)، open-mechanic https://github.com/speed785/open-mechanic (MIT، بيستعمل Claude). كلهم بيحتاجوا قطعة ELM327 بالسيارة. مثبّتين بالسحابة تحت /home/user/apps/obd (مش دائم).
- free-for-dev (استضافة وإيميل وذكاء اصطناعي مجاني): https://github.com/ripienaar/free-for-dev. مدموجة بمهارة free-services.

## مهارات مجموعة Byblos (بهالمستودع)

animation · byblos-master · engineering · free-services · infrastructure · interface-design · marketing · meta-harness · meta-observer · nosql · playwright · security-audit · seo · setup · technical-it-analyst · ui-styling · web-performance-audit · website-rebuilder · launch-readiness · app-store-launch

## طلبات جاهزة للنسخ

**تجهيز website-rebuilder بجلسة جديدة:**
```
شغّل bash .claude/skills/website-rebuilder/setup.sh وقلّي إذا كل شي OK.
```

**البحث عن أول شركة (غيّر المجال والمدينة):**
```
استخدم مهارة website-rebuilder للبحث عن شركات <المجال> في <المدينة> مواقعها قديمة.
اعرض عليّ أفضل شركة مع الرابط وسبب الاختيار. لا تبدأ البناء قبل موافقتي.
بعد موافقتي، استخدم معلومات الشركة وصورها الحقيقية لبناء نموذج موقع من أربع صفحات يناسب الموبايل، وجهّز صورة قبل وبعد. لا تخترع معلومات، ولا تنشر شيئًا أو تتواصل مع الشركة.
```

**تجربة على موقعك أنت:**
```
استخدم مهارة website-rebuilder على https://byblos-sicherheit.de . ابنِ نموذجاً من أربع صفحات بمعلوماتنا الحقيقية فقط وجهّز صورة قبل وبعد. لا تنشر شيئاً.
```

**فحص سرعة الموقع:**
```
استخدم مهارة web-performance-audit على https://byblos-sicherheit.de . قِس أولاً على جوال ضعيف وإنترنت بطيء، وأعطني خطة P0/P1/P2. لا تعدّل شيئاً قبل موافقتي.
```

**تحليل فيديو:**
```
استخدم rea-video لتحليل هذا الفيديو (أملك حق استخدامه): <المسار> واقترح خطة لفيديو مشابه.
```

**تطبيق موبايل (آيفون/أندرويد) بـ Expo:**
```
استخدم مهارات expo: اعملي تطبيق بسيط لـ Byblos (صفحة خدمات + زر اتصال) وشغّله على تلفوني عبر Expo Go. اشرحلي كل خطوة بالعربي.
```

**تصليح خطأ أو ميزة جديدة بطريقة مرتبة:**
```
استخدم superpowers و karpathy-guidelines: <وصف المشكلة أو الميزة>. اكتب خطة قصيرة، اختبار أول، وغيّر بس اللازم.
```

**فحص قبل الإطلاق:**
```
استخدم launch-readiness على مشروعي. اعطيني تقرير أول (A الأمان، B تسجيل الخروج، C المفاهيم المهمة هلأ) وما تغيّر شي قبل موافقتي.
```

**تطبيق للمتجر:**
```
استخدم app-store-launch و expo: ابنيلي تطبيق <الوصف>، افحصه زي مراجع Apple، وما تقول إنه منشور قبل ما يكون منشور فعلاً.
```

**فحص مهارة جديدة من GitHub قبل التثبيت:**
```
افحص هذا المستودع قبل التثبيت حسب قواعد المهارات الموثوقة في CLAUDE.md: <رابط GitHub>. لا تشغّل أي سكربت قبل الفحص.
```

## مهم

- بألمانيا ممنوع تبعت إيميلات إعلانية لشركات بدون موافقتهم (§7 UWG). اعرض النموذج بزيارة أو بمكالمة.
- إذا اشتغلت بالسحابة، كل شي مثبّت بيضيع لما تخلص الجلسة، إلا الأشياء المحفوظة بهالمستودع.
