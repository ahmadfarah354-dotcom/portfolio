---
lang: ar
dir: rtl
slug: /ar/blog/why-is-my-website-not-showing-on-google/
alternate_en: /blog/why-is-my-website-not-showing-on-google/
title_tag: "كيف أُظهر موقعي في جوجل؟ أسباب عدم الظهور وحلها"
meta_description: "موقعك لا يظهر في جوجل؟ اعرف خلال دقائق هل المشكلة في الاكتشاف أم أرشفة الموقع أم الترتيب، مع خطة من 5 خطوات وحل كل سبب."
h1: "لماذا لا يظهر موقعي في Google؟ وكيف أُظهره في النتائج"
date_published: 2026-12-11
date_modified: 2026-12-20
author: Ahmad Abu Farah
og_image: /img/blog/search-console-page-indexing-abufarah.webp
excerpt: "موقعك لا يظهر في جوجل؟ اعرف خلال دقائق هل المشكلة في الاكتشاف أم أرشفة الموقع أم الترتيب، مع خطة من 5 خطوات وحل كل سبب."
schema: _blog/why-is-my-website-not-showing-on-google.ar.schema.json
---

# لماذا لا يظهر موقعي في Google؟ وكيف أُظهره في النتائج

أنشأت موقعك. بحثت عنه في Google. ولم تجده.

لا تقلق، فالسبب في أغلب الحالات واحد من ثلاثة:

1. Google لم يكتشف موقعك بعد.
2. Google وجد موقعك لكنه لم يؤرشفه، أي لم يضفه إلى فهرسه.
3. موقعك مؤرشف، لكنه يظهر في صفحات متأخرة.

لكل سبب حل مختلف. لذلك ابدأ بمعرفة سببك أنت.

## الخطوة الأولى: هل موقعك مؤرشف أصلًا؟

اكتب في خانة البحث في Google:

`site:example.com`

ضع اسم موقعك مكان example.com.

- **ظهرت صفحات؟** موقعك مؤرشف، والمشكلة في الترتيب. انتقل إلى السبب الثالث.
- **لم يظهر شيء؟** المشكلة في الاكتشاف أو الأرشفة. أكمل القراءة.

![نتيجة بحث site:abufarah.com في جوجل تظهر فيها صفحات موقع أحمد أبو فرح المؤرشفة](/img/blog/google-site-search-abufarah.webp)

*مثال حقيقي: بحث site:abufarah.com يُظهر صفحات الموقع المؤرشفة في Google.*

للتأكد أكثر استخدم [Google Search Console](https://developers.google.com/search/docs/fundamentals/get-on-google?hl=ar). هي أداة مجانية من Google تخبرك هل صفحتك مؤرشفة، ولماذا إن لم تكن.

![تقرير فهرسة الصفحات في Google Search Console لموقع abufarah.com يظهر فيه 22 صفحة مفهرسة و0 صفحات غير مفهرسة](/img/blog/search-console-page-indexing-abufarah.webp)

*تقرير «فهرسة الصفحات» في Search Console لموقع abufarah.com: 22 صفحة مفهرسة، ولا صفحات مستبعدة. لمثال أوسع على قراءة Search Console، شاهد [دراسة حالة السيو التقني لموقع ثنائي اللغة](/ar/case-studies/bilingual-website-technical-seo/).*

## السبب الأول: Google لم يكتشف موقعك بعد

**الموقع جديد.** تقول Google إن الأرشفة [قد تأخذ من يوم أو يومين إلى بضعة أسابيع](https://support.google.com/webmasters/answer/7474347). ولا تضمن Google أرشفة أي موقع.

**لا روابط تشير إليك.** يجد Google المواقع الجديدة غالبًا عبر روابط من مواقع أخرى. موقع بلا روابط يشبه محلًا بلا لافتة.

**الحل:**

- أضف موقعك إلى Search Console.
- أرسل خريطة الموقع (Sitemap).
- اطلب أرشفة الصفحة الرئيسية.
- ضع رابط موقعك في حساباتك على مواقع التواصل، وفي ملفك على Google Business Profile.

## السبب الثاني: Google وجد موقعك لكنه لم يؤرشفه

غالبًا يكون السبب خطأً صغيرًا نُسي بعد الإطلاق:

- **علامة noindex:** أمر يطلب من Google ألا يؤرشف الصفحة. يُوضع أثناء بناء الموقع ثم يُنسى. في WordPress افحص خيار إخفاء الموقع عن محركات البحث في الإعدادات ← القراءة.
- **ملف robots.txt يحظر Google:** سطر واحد خاطئ فيه قد يمنع Google من قراءة الموقع كله.
- **كلمة مرور أو عطل في الخادم:** إن لم يستطع Google فتح الصفحة، فلن يؤرشفها.
- **محتوى ضعيف أو مكرر:** أحيانًا يقرأ Google الصفحة ويقرر أنها لا تضيف جديدًا، فيتركها.
- **موقع مبني على JavaScript:** بعض المواقع الحديثة لا تُظهر نصها إلا بعد تشغيل البرمجة في المتصفح، وهذا [قد يؤخر Google](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics).

**الحل:** افحص الصفحة بأداة «فحص عنوان URL» في Search Console. ستخبرك بالسبب مباشرة. أصلحه، ثم اطلب الأرشفة مرة واحدة.

## السبب الثالث: موقعك مؤرشف لكنه لا يتصدر النتائج

الظهور شيء، وتصدر نتائج البحث في جوجل شيء آخر. هذه أكثر الأسباب شيوعًا:

- **صفحتك لا تجيب عمّا يبحث عنه الناس.** ابحث عن كلمتك وانظر إلى النتائج الأولى. إن كانت كلها مقالات، فلن تدخل بينها صفحة بيع. والعكس صحيح.
- **تستخدم كلمات غير كلمات جمهورك.** افتح تقرير الأداء في Search Console، وانظر بأي كلمات يجدك الناس فعلًا. ثم اتبع [دليل اختيار الكلمات المفتاحية](/ar/blog/keyword-research/).
- **المنافسون أقوى منك الآن.** موقع عمره أسابيع لا يسبق مواقع عمرها سنوات بسرعة. ابدأ بأسئلة محددة يتجاهلها الكبار.
- **نشاطك محلي.** في بحث مثل «مطعم في عمّان» يعرض Google الخريطة أولًا، وهي تعتمد على ملفك في Google Business Profile. اقرأ [دليل Google Business Profile للمطاعم في الأردن](/ar/blog/google-business-profile-restaurants-jordan/) لترى كيف يُضبط عمليًا.

## كيف أُظهر موقعي في جوجل؟ خطة من 5 خطوات

1. أضف موقعك إلى Google Search Console.
2. أرسل خريطة الموقع، واطلب أرشفة الصفحة الرئيسية.
3. تأكد أن لا شيء يمنع Google: لا noindex، ولا حظر في robots.txt، ولا كلمة مرور.
4. اربط صفحاتك ببعضها، واحصل على أول روابط من حساباتك ومن مواقع تعرفك.
5. اكتب كل صفحة لتجيب عن سؤال يبحث عنه جمهورك.

ثم انتظر أسبوعًا على الأقل قبل أن تحكم.

## أخطاء تؤخرك

- **طلب الأرشفة كل يوم.** [لا توجد طريقة لإجبار Google على الإسراع](https://developers.google.com/search/help/crawling-index-faq?hl=ar).
- **شراء الروابط أو خدمات «الأرشفة السريعة».** شراء الروابط [مخالف لسياسات Google](https://developers.google.com/search/docs/fundamentals/get-on-google?hl=ar).
- **تغيير روابط الصفحات دون تحويل 301.** تخسر ما بنيته وتبدأ من الصفر.

## أسئلة شائعة

**كم يحتاج الموقع الجديد ليظهر في جوجل؟** من يوم أو يومين إلى بضعة أسابيع حسب Google، ولا يوجد موعد مضمون.

**هل خريطة الموقع تضمن الأرشفة؟** لا. هي تساعد Google على إيجاد صفحاتك فقط.

**ما الفرق بين الأرشفة والفهرسة؟** لا فرق. «الأرشفة» هي الكلمة الشائعة عربيًا لما تسميه Google «الفهرسة».

**لماذا يظهر موقعي عند البحث باسمه فقط؟** لأنه مؤرشف لكنه لا يتصدر بعد. راجع السبب الثالث.

## الخلاصة

اعرف أولًا أين تقف: اكتشاف، أم أرشفة، أم ترتيب. بعدها يصبح الحل واضحًا.

معرفة أين يتعثّر الموقع هي جوهر [خدمات السيو التقني](/ar/expertise/#technical-seo) التي أقدّمها.

تحتاج مساعدة في تشخيص موقعك؟ [تواصل معي](/ar/contact/) وسأساعدك في معرفة أين تقف المشكلة. وإن أردت أن تعرف الأسعار أولًا، فاقرأ [دليل تكلفة السيو في الأردن](/ar/blog/seo-cost-jordan/).

## المراجع

1. [لماذا صفحتي غائبة عن بحث Google؟](https://support.google.com/webmasters/answer/7474347) (Google Search Console Help)
2. [عرض موقعك الإلكتروني في نتائج البحث على Google](https://developers.google.com/search/docs/fundamentals/get-on-google?hl=ar) (Google Search Central)
3. [الأسئلة الشائعة حول الزحف والفهرسة](https://developers.google.com/search/help/crawling-index-faq?hl=ar) (Google Search Central)
4. [تقرير فهرسة الصفحات](https://support.google.com/webmasters/answer/7440203?hl=ar) (Google Search Console Help)
5. [منع الفهرسة باستخدام noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) (Google Search Central)
6. [أساسيات SEO لمواقع JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) (Google Search Central)
7. [دليل تحسين محركات البحث للمبتدئين](https://developers.google.com/search/docs/beginner/get-started?hl=ar) (Google Search Central)
