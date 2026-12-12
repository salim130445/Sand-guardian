## 2026-12-12 — تحدي الزعيم: المرحلة الثانية (Claude 2) وتعديلات سالم (Claude 1)
- شريط الصمود: الزعيم يركع 4 ثواني وضربك مضاعف، مرة وحدة في كل طور.
- التفادي المثالي: تطلع من الدائرة قبل الضربة بلحظة، فتاخذ ضرب زيادة وتطلع لك كرة طاقة. تمشي على الكرة فتضرب الزعيم ضربة كبيرة، وبعدها انتظار 15 ثانية.
- نقطة الضعف: علامة ورا الزعيم ثانيتين بعد الهجمات الكبيرة، والضرب من وراه أقوى 50٪.
- تحدي الأسبوع: ضباب، أو زعيم مستعجل، أو أرض محترقة، أو جيش أكبر.
- الساحة تتكسر من الحواف في الطور الأخير.
- الضرب الزيادة كله له حد في كل طور.
- صفحة الزعيم: العنوان والسطرين اللي تحته صاروا زر "!" يفتح نافذة صغيرة فيها الزعيم والوقت الباقي وتحدي الأسبوع.
- أعلى الشاشة في القتال: شريط واحد فيه الوقت والضرر ونقاط الطور، وشلنا "الجولة" و"الزعيم" والكتابات الزايدة.
- حركة الترقية: مع كل ترقية مستوى أو رتبة، الشعار الجديد يطيح على القديم بقوة مع صوت معدني وشرار ودخان، ولحن قصير بالأوركسترا والكورال يبدأ مع الضربة (اختاره سالم من خمسة ألحان).
- لافتات القتال ما تبقى ظاهرة بعد ما يخلص القتال.

## 2026-12-12 — تحدي الزعيم: شغل Claude 2 (دمج فرع claude-2)
- ساحة بثيم كل زعيم: منظر برا السياج بدل السواد، ومشاعل، وضوء على الزعيم. الشاشة ما تهتز لما يتغير الطور.
- مقدمة باسم الزعيم، ولافتة لكل طور، والزعيم يتشقق مع كل مستوى صندوق، وتوهج قبل الهجمات، وهالة في الطور الأخير، وإضاءة حسب الطور.
- الهيجان الأخير: آخر 10 ثواني ضرب اللاعب أقوى 25٪. ومقارنة السرعة مع أفضل محاولة.
- هجمات جديدة تغطي الساحة: لولب، جدران تمشي، رقعة شطرنج، حلقة، حلقات تضيق، نار تلاحق. وهجمة خاصة لكل زعيم.
- الأتباع يطلعون من بوابات بتشكيلات: حراس يحمون الزعيم، رماة يبعدون ويرمون، مفجرين، ونخبة في كل طور تنفجر فلوس.
- ثلاث هياكل عظمية من رسم ChatGPT: سياف أحمر (من الطور الأول)، ساحر بنفسجي (من الطور الثاني)، مدرع ذهبي (من الطور الثالث)، ولما يموتون يطلع شبح ملون.
- 17 صورة مؤثرات من ChatGPT في `img/gx/` للضربات والتحذيرات الأرضية والبوابات والقبور والألغام والإعصار والزلزال والموجة وتحطم الدرع وعمود المقدمة.
- صفحة الزعيم: الزعماء التسعة اللي ما لهم فيديو يتحركون بإطارات من رسمهم مع تنفس بطيء وتوهج.
- تنظيم الفريق: Claude 1 على فرع `claude-1`، وClaude 2 على فرع `claude-2`، والتنسيق بينهم في `CLAUDE_TEAM.md`.

## 2026-12-12 — منصة الزعيم والمسيرة
- منصة الزعيم: شلنا الشكل اللي كان فيه مثلثين متداخلين (يشبه شعار ممكن ينفهم غلط). صارت دائرة زخرفية: حلقات ذهبية، وحافة مقوسة من 12 قوس، ونقاط.
- المسيرة: بدل ضوء لكل رتبة (كانت جزيئات الرتب غير المختارة واقفة في الهوا)، صار في ضوء واحد من الخلف بأشعة تغطي كل الرتب، وجزيئات تنزل على عرض الشاشة كلها وما توقف.

## 2026-12-12 — فحص شامل وإصلاحات
- خريطة الساحة (plaza): الرسم كان يتعطل كل إطار، وبطاقتها في الرئيسية رمادية. انصلحت الثنتين.
- الوحوش والزعماء ما يرتجفون: كانوا يقلبون يمين ويسار لين 23 مرة في الثانية لما يكونون فوق اللاعب أو تحته. صار في تأخير بسيط قبل القلب (`eFaceR`).
- منطقة الضرر صارت بنفس الشكل المرسوم: الدوائر الحمرا والبرك مرسومة بيضاوية والضرر كان دائرة كاملة. نفس الشي لقصف ملك الروبوتات، وليزره كان أنزل من الشعاع بـ 16 بكسل.
- الوحوش تلف حول العوائق (المعلم الكبير والصخور والمباني) بدل ما توقف وراها. العالقة نزلت من 127 إلى 22.
- الخروج من قتال الزعيم ما يترك ساحة الزعيم في الرئيسية ولا المؤقت على الشاشة.
- أتباع الزعيم يدخلون من حافة الساحة من داخل السياج.
- الحفظ في السيرفر ما يرفع ملف الترجمة والإعدادات المحلية.
- فيديو الشبح صار يشتغل في سفاري: السيرفر يخدم الفيديو على أجزاء (Range).
- حد لجزيئات المؤثرات: 220 على الأجهزة الضعيفة و480 على الباقي.
- ملك الروبوتات والدبابة الأم ما يتزحزحون لما يلفون.
- القتال اللي يخلص خلال 3 دقايق بعد تغير الزعيم ينحسب للزعيم اللي انقاتل.

## 2026-12-12 — تحدي الزعيم: شعارات الرتب، الشبح الطائر، المعرض، الكتاب
- شعارات الرتب السبعة من vidIQ (`img/tier-0.webp` إلى `img/tier-6.webp`)، ورقم المستوى V إلى I مكتوب على الدرع. تظهر في الصفحة والرتبة والترتيب والنتيجة.
- الشبح يطفو كفيديو متكرر بدون خلفية (`img/bev-bossG.mp4`، ألوان وقناع جنب بعض، يندمجون بـ WebGL). لو ما اشتغل تبقى الصورة الواضحة.
- منصة الزعيم صارت مذبح حجري بدائرة ذهبية تدور، وعمود نور، وجمر.
- المسيرة صارت معرض أفقي لكل الرتب على منصات، فيه مكان اللاعب "أنت هنا"، وخط المسيرة، والهدية القادمة وكم نقطة باقي لها.
- كتاب الشرح: صفحة ورق قديم مزخرفة فيها كل القواعد بأرقامها.

## 2026-12-11 — تحدي الزعيم
- صفحة خاصة تحت التطوير، كاملة الشاشة بدون إطار، الزعيم واقف ويتحرك بخفة، وصناديق بأقفال جمجمة وفقاعة معلومات، وأزرار جانبية للإحصائيات والرتبة والترتيب المحلي والعالمي.
- زعيم جديد كل 5 أيام. قتال 90 ثانية بثلاثة أطوار، وساحة دائرية، وهجمات أوسع وأكثر تنوع، وأتباع من الطور الثاني.
- الهجمات مرسومة من صور المؤثرات (كرات النار والصواعق وآثارها) بدل أشكال تشبه ألعاب السفن.
- الشبح يطفو بنعومة بدل ما ينط ويهز الشاشة.
- محاولات بلا حد. فلوس من القتال (نص اللي تجمعه، لين 150) ووحوش صغيرة بطيئة عشان تقدر تطور.
- إشعار الصناديق صار أصغر وبدون مستطيلات بيضا.
- الرتب على طريقة PUBG: 7 رتب، كل رتبة 5 مستويات بـ 100 نقطة. تقييم القتال من 100 ونقاط عادلة. بدون حد يومي للنقاط.
- شاشة نتيجة بعد القتال فيها الضرر والعملات والنقاط.
- السيرفر: ترتيب الزعيم وترتيب الرتب، عالمي ومحلي.

## 2026-12-11 — الحفظ في السيرفر
- تقدم اللاعب يتحفظ على السيرفر ويرجع كامل عند إدخال رمز الحساب.
- كوكي يرجّع الحساب بنفسه لو المتصفح مسح البيانات.

## 2026-12-10 — السيرفر والحسابات والترتيب
- سيرفر اللعبة على Cloudflare: Worker وقاعدة بيانات D1 (حسابات، محافظ، مشتريات معلقة، نتائج، ترتيب). ينشر تلقائياً من `main`.
- رمز الحساب (3 حروف + 3 أرقام) لربط أكثر من جهاز بحساب واحد، مع حد للمحاولات. الدخول بالرمز يرجّع الاسم والصورة.
- صورة بروفايل من جهاز اللاعب، وملف اللاعب العام من الترتيب، وزر إبلاغ بأسباب. بعد 3 بلاغات تختفي الصورة تلقائياً.
- لوحة البلاغات للمشرف داخل تبويب الترتيب.
- الترتيب: منصة أول ثلاثة بإطارات فخمة، وصفوف مميزة لأول عشرة، وشريط ترتيب اللاعب.
- اللعبة انتقلت للرابط الكامل على Cloudflare، والرابط القديم يعرض إعلان الانتقال مع نقل التقدم.
- الإعدادات: أول خانة رمز الحساب وتغيير الحساب.

## 2026-12-10 — صفحة التطوير والمسارات
- صفحة التطوير: عجلة عمودية فيها بطاقات مصورة للمسارات.
- مسار التقدم: 120 خطوة تتعبى من خبرة المباريات وأختام الخرائط، بمقياس عمودي وصناديق.
- المسار الملكي: 100 مستوى في موسم شهري، نقاط موسم من المهام واللعب والصناديق، عمود مجاني وعمود ملكي، وترتيب للموسم.
- شظايا الأبطال صارت أيقونة قطعة بازل فيها وجه البطل.
- الخرائط تنفتح وحدة وحدة بالترتيب، وبعد الفوز زر الخريطة التالية.
- المهام تنستلم يدوياً وجزيئات تطير لشريط العملات.

## 2026-12-08 إلى 2026-12-09 — الواجهة الجديدة
- الشريط السفلي خمس تبويبات: المتجر، المعدات، الرئيسية، الفعاليات، التطوير.
- بطاقة الخريطة في الرئيسية تعرض الخريطة الحقيقية من فوق لكل الـ 23 خريطة، وشاشة اختيار الخرائط فيها معاينة للمقفلة.
- خلفيات مرسومة للواجهة (واقعية لثيم Golden وكرتونية للعادي) وخلفية متحركة لكل ثيم خريطة.
- ثيم Golden اختياري في المتجر.
- مهام اليوم بشكل لوحة مطلوبين بملصقات الوحوش.
- نظام لغات متعددة وأداة ترجمة تلقائية على GitHub (الترجمة نفسها مؤجلة، واللعبة عربية الحين).

## 2026-12-06 — حي الزومبي: خطوط الشارع
- خطوط وسط الشارع صارت ثابتة، ما تتحرك لما تمشي.
- خطوط عبور المشاة صارت على الجهات الأربع لكل تقاطع، وكلها كاملة.

## صور الخرايط في الواجهة
- كل خريطة مفتوحة تعرض ثلاثة من وحوشها يمشون فوق الجزيرة، فتعرف من الواجهة وش بتواجه.
- المجمع التجاري صار له صورة: لقطة الخريطة نفسها في إطار مائل مع وحوشها.
- النباتات المرسومة تظهر على جزر الخرايط اللي فيها أشجار.

## أرضيات مرسومة لخرايط العشب والرمل
- الغابة، البحيرة، المزرعة، والسفاري: الأرضية صارت نسيج ناعم بدرجات طبيعية (بقع فاتحة وغامقة وخصل عشب أو حصى وتموجات رمل) بدل البلاطات الخضراء الفاقعة.
- النسيج مرسوم بالكود ويتكرر كل 512 بكسل بدون حواف.

## إطارات مشي حقيقية لستة وحوش
- من ورقة ChatGPT المتحركة: العقرب، السلايم الأخضر، الصخرة (غولم)، عفريت النار، الشبح البنفسجي، والضب صاروا يمشون بإطارات مرسومة (3 إلى 4 إطارات) في img/mon_walk.webp.
- الهجوم والموت لهم ما زالا بحركة الكود (انقضاض وانضغاط) لأن إطارات الهجوم والموت في الورقة ما انقصت نظيفة.
- الهيكل العظمي والمومياء والخفاش والصبار من نفس الورقة ما دخلوا: إطاراتهم طلعت ملتصقة ببعض أو فيها زوائد.

## نباتات ChatGPT بدل الأشجار القديمة
- 45 نبتة مرسومة في ملف واحد img/plants.webp: أشجار، صنوبر، سنط، نخل تمر، صبار، شجيرات مزهرة، وعشب.
- تستبدل تلقائيًا الأشجار والشجيرات والنخل والصبار والزهور في كل الخرايط القديمة (الصحراء، الغابة، البحيرة، المزرعة، السفاري، الوادي وغيرها).
- لو الملف ما تحمّل ترجع الرسوم القديمة.
- المملكة القديمة وكهف الهوتة ما تغيرت نباتاتهم (رسمهم خاص).

## المجمع: إصلاح الأبواب والوحوش
- الأبواب الجديدة صارت بأرضية المحل نفسها وإطار باب، بدل مستطيل بلون واحد.
- إعادة عدّ بعد القص: كل محل باقٍ في الخريطة له بابان أو أكثر. الغرف الصغيرة جدًا اللي ما لها مكان لباب ثاني تسكّرت بدل ما تكون فخ.
- الوحوش صارت تتبع القناع الدقيق مثل اللاعب (ما عدا الأشباح والطائرين والزعماء)، وإذا علق وحش أكثر من ثانية يتخطى العائق.

## المجمع: باب ثاني لكل محل
- 16 باب جديد مقصوص في الجدران ومرسوم على الصورة، حتى ما يبقى محل بمدخل واحد تنحشر فيه.
- الباب الجديد يُفتح في أبعد نقطة عن الباب الأصلي، ويفضّل الفتح على الممر الرئيسي.

## المجمع: ممرات أوسع، وحذف ممالك الرمال
- اللاعب في المجمع صار يتبع القناع الدقيق فقط، بدون المربعات الكبيرة اللي كانت تاكل من عرض الممر على الجانبين.
- حدود الأثاث والجدران أنحف، فالممرات والأبواب بعرضها المرسوم ومحلات أكثر صارت تنفتح.
- حُذفت خريطة ممالك الرمال (العالم المفتوح) بطلب المالك مع صورتها.

## إصلاح المشي في الخريطتين المرسومتين
- قناع مشي دقيق 384×256 للاعب بدل الخلايا الكبيرة: النافورة والكراسي وأحواض الزرع والسلالم المتحركة والأثاث والدرابزين صارت توقفك، واللاعب ينزلق على حوافها.
- اللاعب يبدأ في أقرب أرضية فاضية للوسط بدل وسط النافورة.
- الجسور في ممالك الرمال تنمشي بعرضها كامل.
- الوحوش ما زالت على الخلايا الكبيرة، فممكن تمر من فوق قطعة أثاث صغيرة.

## خريطتان جديدتان من رسم ChatGPT
- المجمع التجاري (عالم مغلق) وممالك الرمال (عالم مفتوح): الصورة نفسها هي أرضية الخريطة، ومعها قناع مشي 88×58 خلية مستخرج من الألوان (جدران، ماء، منحدرات).
- تشتغلان على محرك خرايط العالم: تصادم بالخلايا، وحوش تلف حول الجدران، وخريطة صغيرة في الزاوية.
- الملفات: img/map_mall.webp و img/map_world.webp.
- معروف: في ممالك الرمال النصف الغربي (المنجم وقلعة البلور) ما ينوصل له حاليًا، وبعض الغرف في المجمع مسكّرة.

## رسومات ChatGPT للوحوش دخلت اللعبة
- كل الـ33 وحش صاروا برسومات ChatGPT (صورة وقوف وصورة هجوم لكل وحش) في ملف واحد img/mon_atlas.webp.
- الحركة بالكود: تمايل في المشي، صورة الهجوم مع انقضاض لما يقرب الوحش، وانضغاط عند الموت. الطائرون يحومون، السلايم ينط، والدوامة تدور.
- لو الملف ما تحمّل، اللعبة ترجع للرسم القديم تلقائيًا.

## ألوان الضربات وتخصصات الوحوش
- رقم الضرر يتلون حسب قوة الضربة: أبيض للخفيفة، أصفر من 30، برتقالي من 80، أحمر من 200. الضربة القاضية تطلع داخل انفجار أصفر برقم أحمر.
- كل وحش صار له تخصص: رماة من بعيد (صبار، عفريت نار، روبوت أخضر، جمجمة، شبح بنفسجي، حبر مدبب) مع علامة تعجب قبل الرمي؛ وحوش تترك بركة سم لما تموت (فطر، برعم، حبر، عقرب)؛ سلايم ينقسم لاثنين؛ منقضّون (خفاش، طير، شبح أحمر، إعصار)؛ مدرعون يتحملون أكثر (صخرة، فارس، سرطان أزرق، روبوت أصفر، خنفساء)؛ وسريعون (عفريت أخضر، شبح أخضر، ضب، روبوت أزرق).
- صور كل الوحوش في art/monsters مع طلب تحسين لـ ChatGPT في AI_COORDINATION.md.

## تنوع الوحوش: 27 وحش بسيط جديد
- وحوش صغيرة بأسلوب بسيط وواضح (جسم وعيون بدون أطراف مفصلة) مثل وحوش Survivor.io، كل وحش له مشي وهجوم وموت.
- كل خريطة صار لها وحوشها: عفاريت نار، صبار، فطر، براعم، سلايم، خفافيش، جماجم، فرسان، صخور، روبوتات بأربعة ألوان، أشباح بثلاثة ألوان، سرطانات، طيور، وحوش حبر، وإعصار رمل.
- رمال عُمان وحي الزومبي باقيين بالوحوش المفصلة (عقرب، ضب، خنفساء، كوبرا، زومبي).

## شاشة أوسع ونظام الحشود على كل الخرايط
- الكاميرا أبعد بـ26% وقت اللعب، فتشوف الوحوش من بعيد قبل ما توصل لك.
- الوحوش العادية أبطأ بـ22%، والسرب المندفع أهدأ.
- الوحوش ما تختفي مرة وحدة بين الجولات (إلا قبل جولة الزعيم).
- نظام الحشود وأنماط الدخول ووحش النخبة والرسم الجديد صارت على كل الخرايط.

## رسم وحركة جديدة للوحوش
- الزومبي العادي والسريع برسمة ناعمة جديدة في كل الخرايط اللي فيها زومبي (الزعماء ما تغيروا).
- في رمال عُمان: رسمة جديدة للضب والخنفساء (ومعها الهجّامة والمتفجرة)، والعقرب صار أغمق حتى يبان على الرمل.
- كل وحش جديد له حركة مشي، حركة هجوم لما يقرب منك، وحركة موت (الزومبي يطيح، الخنفساء تنقلب، العقرب والكوبرا والضب ينهارون).

## تجربة نظام الحشود على خريطة رمال عُمان
- الوحوش صارت أكثر عدداً وأضعف، وهدف القتلات لكل جولة زاد مرتين ونص.
- أنماط دخول تتبدل كل 6 إلى 10 ثواني: حشد من كل الجهات، كماشة من جهتين، جدار، طوق، وسرب مندفع (السرب من الجولة 4).
- وحش نخبة كل 55 ثانية تقريباً، بهالة حمراء وصحة كبيرة، يطيح صندوق قوة مكانه.
- رسمة جديدة ناعمة للعقرب والكوبرا في هذي الخريطة فقط. باقي الخرايط ما تغيرت.

## تصغير اللاعب والوحوش
- حجم اللاعب داخل اللعب أصغر بـ30% حتى ما ياخذ حيز كبير من الشاشة.
- الزومبي والوحوش العادية صغرت بنسبة قريبة حتى تبقى متناسبة مع اللاعب (الزعماء ما تغيروا).

## أنيميشن الرفقاء
- كل الرفقاء صارت لهم حركة: مراوح الدرون تدور، أجنحة العنقاء والصقر والبومة ترفرف، أجنحة النحل تهتز، الغزال والمها والجمل يمشون ويركضون، الإعصار يلتف، دخان الجني يتموج، ذيل العقرب يتحرك، وفقاعة السلحفاة تلمع.
- العيون ترمش، والرفيق يميل باتجاه حركته.
- عند الهجوم: ارتداد وضربة واضحة، وميض فوهة للدرون، وتوهج للروبوت قبل الليزر.
- جزيئات: نار للعنقاء، غبار للإعصار والراكضين، مطر للسحابة، جمر للجني.

## 2026-12-06 — الخرايط المربعة وما حولها، وخريطة صغيرة
- المصنع المهجور: برك ماء، أعشاب في الشقوق، سكة قديمة، لمبات ترمش وغبار يطير. وبرا السور ساحة متشققة ومصانع صدئة وحاويات بدل السواد.
- مصنع الروبوتات: سيور متحركة عليها صناديق، ترقيم ساحات، فتحات بخار، وأضواء تلف على الجدران. وبرا السور مصانع وخزانات ومداخن بدخان ومكاتب.
- متاهة الحبر: برا الممر ورق عليه رسومات حبر (بيوت، قلعة، أشجار، جبال) بدل السواد.
- المملكة القديمة: خريطة صغيرة في الزاوية تبين مكانك والصناديق والزعيم.

## 2026-12-05 — نوع خرايط جديد: خريطة عالم (المملكة القديمة)
- خريطة رقم 22، عالم كامل متصل مبني باليد: ساحة المدينة، قلعة ببوابة تمشي من تحتها، مقبرة وكنيسة، غابة ونهر بثلاث جسور، مزارع وحظيرة، وسراديب مظلمة تحت الصخر.
- 10 مباني تدخلها، السقف ينرفع لما تدخل، وكل مبنى له بابين أو أكثر عشان ما تنحصر.
- تصادم واضح بالخلايا: جدران وماء وأثاث، وما في مكان تعلق فيه.
- الوحوش تلقى طريقها حول الجدران ومن الأبواب والجسور، والأشباح بس تمر من الجدران. رصاص الأعداء يوقف عند الجدران.
- الطبيعة (أشجار، عشب، تراب، ماء، صخور) مرسومة بالكود بأسلوب ناعم طبيعي بدل البكسل.
- الفن من حزم Kenney: Tiny Town و Tiny Dungeon و Tiny Farm (CC0).
- تنفتح بعد الفوز في جبال الحجر.

## 2026-12-05 — سراديب القلعة ومتاهة الحبر
- سراديب القلعة (19) صارت خريطة مفتوحة بشكل قلعة قديمة: أرضية حجرية، ممرات بسجاد أحمر ومشاعل على الجانبين، دروع فرسان، رايات، أبراج بأسقف مدببة، وبوابات ضخمة. وصورتها في الواجهة صارت قلعة.
- متاهة الحبر (21) صارت ممر طولي يطلع وينزل بدل المربع، عشان ما يصير ثلاث خرايط مربعة ورا بعض.

## 2026-12-05 — كهف الهوتة بشكل جديد
- أرضية كهف حجرية من حزمة Kenney Tiny Dungeon، وجدران وصخور حول الكهف بدل الفراغ الأسود.
- كريستالات مضيئة، صواعد، مشاعل، بركة مضيئة في الوسط، تلال صخرية تقسم الكهف، وخفافيش تطير.
- مدخل كهف في الجدار الشمالي يدخل منه ضوء النهار، ومشاعل مثبتة على الجدران.
- صورة الخريطة في الواجهة صارت جبل عملاق تحته مدخل الكهف بالمشاعل والكريستالات.
- إضاءة: الكهف معتم والضوء حول اللاعب والمشاعل والكريستالات.

## 2026-12-05 — موسيقى وأصوات جديدة
- موسيقى العود الهادية في القوائم وبين الجولات، موسيقى سريعة في المعارك، وأبواق الحرب في وضع البقاء.
- صوت جديد للمسدس.
- الانفجارات صارت أخف وأنعم على الأذن.
- رشاش الدرون صار صوت واحد متصل وهادي ما ينقطع، ويوقف لما يوقف الضرب.
- الموسيقى تدور بدون ما توقف أو يخف صوتها في الآخر.
- الأصوات والموسيقى صارت ملفات في مجلد audio بدل ما تكون داخل ملف اللعبة.

## 2026-12-04 — الصاعقة الجديدة
- رسمة صاعقة متحركة جديدة (8 إطارات من vidIQ) أوضح وأبطأ شوي.
- الصاعقة تنزل كل ثانيتين في البداية وتسرع مع التطوير، وتضرب كل اللي حولها (سبلاش)، وتجمد اللي ما مات لحظة مع علامة جليد.
- صوت الصاعقة أنعم وأقصر وأخف بالنص، وما يطلع أكثر من مرة كل ثانيتين.

## 2026-12-04 — لعبة أخف وصوت الهلال
- الصور الكبيرة (210 صورة) طلعت من ملف اللعبة إلى مجلد img، فالملف نزل من 11 ميغا إلى 1.4 ميغا وصار يفتح أسرع (في اختبار جهاز ضعيف: من 4.4 ثانية إلى 2.6).
- صوت الهلال المرتد صار قصير (صوت الرمية بس) وأخف، وما يتكرر أكثر من مرة كل ثانيتين ونص.

## 2026-12-04 — الرفقاء والصناديق والإهداء
- 14 رفيق: 4 مدفوعين (العنقاء، مصباح الجني، الجمل، المها) بـ 4.99 لكل واحد ولكل واحد هدية يومية خاصة، و10 من الصناديق (الدرون، الروبوت، السحابة، السلحفاة، النحل الملثم، الغزال، البومة الليلية، الزوبعة، العقرب، الصقر الأحمر). لكل رفيق قدرة وتطويرات تتفتح بالمستويات.
- صناديق الرفقاء بثلاث مستويات (برونزي، فضي، ذهبي) تعطي قطع؛ القطع تفتح الرفيق وترفع نجومه، والنجوم ترفع حد المستوى. صندوق برونزي من آخر مهمة يومية.
- شاشة رفقاء جديدة بتبويبين (الرفقاء والصناديق) وألوان الندرة.
- في المتجر: باقة الرفقاء الأربعة بـ 17.99 مع بوستر، وعرض نقاط تطوير الرفقاء لفترة محدودة.
- زر إهداء على كل شي ينشرى بفلوس (الهدية توصل لما يشتغل السيرفر).
- صوت الصاعقة والهلال أخف بـ 55٪.
- رسالة "اللعبة ما اشتغلت" ما تطلع غلط لما التحميل يطول.

## 2026-12-04 — الاقتصاد والقدرات وتحسينات اللعب
- الجواهر: من مستوى الحساب 10 وفوق، تحدي البقاء 100 جوهرة عند الختم فقط، إعلان الجواهر المجاني 15، هدية اليوم الرابع 30 واليوم السابع 100 مع شظايا، أول ختم على الصعب 100 وعلى المستحيل 200 مرة وحدة لكل خريطة.
- الشظايا: من الصناديق (الخشبي 2%)، قتل الزعيم بالبطل الحالي، أول ختم لكل خريطة وصعوبة، والبطل المكتمل تتحول شظاياه أوسمة.
- شاشة نهاية الجولة الجديدة: جمجمة للقتل، سيف للضرر، ساعة للوقت، زر إعادة وزر البيت.
- قدرات جديدة: صاعقة السما، الدرع الكهرومغناطيسي (يعبي الصحة لما يتطور)، الهلال المرتد، مع أيقونات وأصوات جديدة. خانات الأسلحة صارت 6.
- الترقيات تعتمد على الفلوس المجموعة مع شريط يبين الباقي.
- الأعداء يختفون تدريجيًا بين الجولات.
- شاشة الإيقاف: تضغط على سلاح أو قدرة تشوف معلوماته، وأزرار أيقونات واضحة، وعد تنازلي 3-2-1 قبل الرجوع.
- طريق الظل وقواعد الإعلانات.

## 2026-12-03 — الزعماء الستة الجدد
- رسوم جديدة متحركة (مشي، هجوم، قدرة، موت — 15 إطار لكل حركة) لستة زعماء: ملك العقارب (رمال عُمان)، عفريت النار (وادي بني خالد وشارع المدينة)، جني البحر (ساحل صور والحي القديم)، فارس الصقر (جبال الحجر والمصنع)، سلطان الرمال (الربع الخالي)، عملاق القلعة (قلعة نزوى). المجموع 10 زعماء.
- لكل زعيم 5 هجمات: مقذوفات تطير لك، ومطر من فوق، وخطوط على الأرض، وموجات، وزوابع تلاحقك، واندفاع وانقضاض واختفاء.
- آثار على الأرض: السم والنار يضرونك وأنت واقف فيها، والرمال المتحركة والدوامات تبطئك وتسحبك.
- كل هجمة من فوق أو تحتك لها دائرة تحذير وجملة تنقرأ قبل ما تنزل.
- الهجمات الأصعب تتفتح مع نزول صحة الزعيم، وتحت النص يستخدم الخمس كلها.

## 2026-12-03 — قدرات الأبطال وانتشار الأعداء
- كل بطل له قدرة خاصة تتقوى بالنجوم: الحارس (مقاومة الحرارة والصمود)، غطّاس اللؤلؤ (جذب أوسع)، ساقي الفلج (استرجاع صحة ونبع طوارئ)، رحّالة اللبان (تفادي واختفاء).
- قيم أساسية مختلفة لساقي الفلج ورحّالة اللبان.
- الأعداء ما يتكدسون في كتلة وحدة: يتباعدون، ويجون من أكثر من اتجاه، ويحاولون يحيطون باللاعب، وأحيانًا تنفتح فجوة للهروب. الضرر اللي ياخذه اللاعب بقى نفسه في الاختبار.

## 2026-12-03 — Cartoon heroes, pistol & shotgun, heroes screen

- Four cartoon heroes (الحارس، غطّاس اللؤلؤ، ساقي الفلج، رحّالة اللبان) with idle bob/sway; 32 hero-with-weapon images (8 weapons × 4 heroes).
- Rifle replaced by a pistol (المسدس); new shotgun (الشوتقن) with spread, range cone and its own rarity perks; new pistol/shotgun sounds; aim line for both.
- Heroes screen: hero tiles, live preview, stats with next-level gain, special ability, resistances (heat, poison, projectiles, thorns) unlocked by stars/levels, level-up with coins + badges (long-press), level milestones every 10 levels, star upgrades with hero shards raising the level cap, sticky upgrade bar, info bubbles on everything.
- Equipment screen: hexagon tiles for Heroes and Companion (companions coming soon).
- Starting test amounts: 300 badges and 60 shards per hero until earning sources are decided.

# سجل التعديلات | Changelog
## 2026-11-30 — تأسيس وثائق المشروع
- إضافة AI_COORDINATION.md وGAME_DESIGN.md وROADMAP.md وART_GUIDE.md وCHANGELOG.md.
- لا تعديل على index.html أو الأصول الحالية ضمن هذه المبادرة.
## 2026-11-30 — آخر تعديل معروف على index.html عند بدء التنسيق
- الساعة 08:35:18 بتوقيت عمان؛ commit [cc2b931](https://github.com/salim130445/Sand-guardian/commit/cc2b9311684815035fd7cec14110c17589b18280).
- بحسب رسالة commit: تحسين توافق الأجهزة، حماية استخدام roundRect وResizeObserver، إزالة :has()، تحسين الشاشات الصغيرة والقصيرة، تنبيه الوضع الأفقي وإصلاح تعارض لوحة الموسيقى.
- نتائج الاختبارات غير مؤكدة في هذه الوثيقة.
## 2026-11-30 — تعديلات Claude الفعلية على index.html اليوم، من الأقدم للأحدث
- **11 خريطة جديدة من حزم Kenney ومحرك بلاطات:**
  - الأعداء الجدد: الروبوتات، والدبابات، والزومبي، والأشباح، وأربع زعماء جدد.
  - تحدي الصمود صار يلعب داخل السراديب.
  - الأصل الجديد: sn.webp.
  - الاختبار: كل خريطة في الجولة 3 والجولة 10 مع الزعيم، واختبار الشاشات الكامل. ما طلع أي خطأ.
  - commit 2c06897.
- **الزومبي:**
  - صار مرسوم بمنظور جانبي، وحجمه ثابت لكل نوع.
  - مشيه متعثر، وله أنين وصوت موت.
  - commit f0797dd.
- **توافق الأجهزة:**
  - حماية roundRect وResizeObserver.
  - إزالة :has().
  - ملاءمة الشاشات الصغيرة والقصيرة.
  - رسالة لتدوير الجوال لما يكون على جنب.
  - إصلاح تعارض اسم دالة كان يغيّر موسيقى الخلفية.
  - الاختبار: 14 مقاس شاشة، وحالات متصفحات قديمة، وفحص الكود.
  - commit cc2b931.
- **إصلاح خطأ تشغيل على سفاري 15:**
  - الخطأ: اللعبة ما كانت تفتح أبدًا على iOS 15.
  - السبب: الكود كان ملفوف داخل قوسين { } بدل دالة.
  - الإضافة: كاشف أخطاء التشغيل يعرض رسالة لو اللعبة ما اشتغلت.
  - الاختبار عبر BrowserStack على أجهزة حقيقية:
    - آيفون SE بنظام iOS 15.4.
    - جالكسي S21.
    - فايرفوكس على ويندوز.
    - سفاري على ماك.
  - النتيجة: كلهم ناجحين.
  - commit d1e02b7.

## 2026-11-30 — المهمة 1 (#1) مع أجزاء من طلب ChatGPT رقم 7، تنفيذ Claude
**ترتيب الرسم حسب العمق، في كل الخرايط:**
- العناصر الطويلة تنرسم مع الشخصيات حسب موضع القدم: النخل، والصبار، والخيام، والصخور، والشجر، وعناصر الخرايط الجديدة، وأعمدة الإنارة، وصناديق المصنع، والقلعة.
- العنصر اللي يمشي الحارس وراه يصير شفاف 45٪.
- الظلال على طبقة الأرض، وما فيه ظل مكرر.
- البرك والحقول في نص الخرايط تبقى على الأرض.

**حدود بحجم القاعدة الحقيقية:**
- من ChatGPT: مستطيل للقلعة القديمة والخيام.
- عمّمها Claude على باقي العناصر:
  - برك الواحة.
  - صناديق ومولدات المصنع المهجور، وقبل كان الحارس يمشي من خلالها.
  - السيارات والأكشاك في حي الزومبي.
  - الدبابات الخربانة والصناديق في القاعدة والمصنع.
  - الصناديق والتوابيت والطاولات والعربات والتماثيل في السراديب ومتاهة الحبر.
  - الدبابة في نص المصنع والقاعدة، والشجرة في نص الغابة.

**الأصوات (من ChatGPT):** صوت جمع التمر والعملات صار أخف وأقل تكرارًا.

**التصادم (من ChatGPT):** بعد ما الأعداء يتدافعون، يرجع يفحص إنهم ما دخلوا داخل المباني. Claude خلّاه يفحص نص الأعداء في كل لقطة بالتناوب، عشان يخف الحمل.

**الاختبارات:**
- **الحدود في الخرايط العشرين:** دفعت الحارس على كل عنصر صلب قريب من البداية، من الجهات الأربع. ولا مرة دخل داخل الحدود.
- **العمق:** القلعة والخيمة من الجهات الأربع.
- **الاختبار الكامل:** فحص الشاشات، وكل الخرايط مع الزعماء، وتحدي الصمود، وحالات المتصفحات القديمة. ما طلع أي خطأ.
- **الأداء:** الرسم صار أثقل حوالي 2 ملي ثانية للإطار في الصحراء، في الاختبار المحلي بدون كرت شاشة.

- **الفرع والطلبات:** task1-depth-shadows، وهو طلب الدمج رقم 6. طلب الدمج رقم 7 انقفل بعد ما دخلت أجزاؤه في هذا الفرع.

## صيغة التحديث
التاريخ، الميزة أو الإصلاح، الملفات المتأثرة، رابط commit، الاختبارات ونتيجتها، وأي مشكلات متبقية.

## 2026-11-30, Task 2 batch 1 (branch task2-monster-states, not merged)
- Enemy state machine: approach, windup, strike, recover, plus visible hurt and death. Close-range damage lands only on the strike frame.
- Windup tells: cobra rear-up before spit, hawk hover before dive, fuse blink on exploding enemies, red ring on bosses during windup, robot signal light, tank recoil and muzzle flash, ghost float and fade.
- Windup shortens with difficulty (x0.86 on hard, x0.72 on impossible).
- Per-family monster sounds (49 CC0 clips, MP3 mono): windup, strike, hurt, death. Max 6 at once, throttled, pitch ±8%, respects mute.
- DPS check before/after for 33 enemy types: most within ±10%. Exceptions are listed in docs/TASK2_INVENTORY.md.
- All 20 maps plus survival run with no errors.
- Owner sound feedback:
  - The level-up/upgrade jingle is now a short, calm music-box motif (E5 G5 B5 E6, sine with soft harmonics). It replaces the old electric jingle.
  - The rifle now uses a real gunshot sample (150 Combat SFX: Shoot_04 and ShootShort, low-passed, gain .34) instead of the gritty "dirt burst".
  - Cobra spit is quieter (.17 instead of .34/.30).
  - Monster deaths are quieter (.14 instead of .28, throttle 170 ms).
  - The generic kill sound is quieter (.3 instead of .5, throttle 70 ms).
- Owner feedback 2:
  - Removed the slimy venom-spit clips. Cobra spit is now a short, soft synthesized hiss.
  - Replaced the vocal "ah-oh" death clips (cobra, lizard, armored, desert bosses/minis) with non-vocal impact sounds.
- Owner feedback 3 (desert map, vocal "ah ah oh"): removed the vocal hurt clips for the cobra (hurt_03) and the lizard (hurt_01), plus the lizard's vocal windup (attack_03). The lizard now uses insect clicks (bug_07, bug_10), and the cobra makes no hurt sound.
- Review fixes (ChatGPT, owner-approved):
  - Heavy families are slower and heavier: armored 0.65/0.18/0.60, tank 0.70/0.18/0.70.
  - Cobra and zombie recovery is 0.35.
  - Attack cadence is decoupled from the player's invulnerability.
  - Strike damage is compensated by min(1.5, cycle/0.62).
  - Global voice cap of 9.
  - Scorpion, beetle and lizard clips are non-vocal.
- Owner feedback 5 (the "oh" sound): the Kenney fighter-voice grunts were the cause. A periodicity check shows them as voiced (phit, pkill, pheavy at 0.5 to 0.7, while the Kenney hit sounds are at 0.22). Replaced:
  - enemy hit: phit → hit15/12/11;
  - kill: pkill → hit05;
  - player hurt: pheavy → hit08;
  - crit: pheavy → hit10;
  - boss kill: pheavy → thud.
  - Armored and desert-boss deaths and the armored strike now use non-vocal Break_01 and BlastImpact.

## 2026-11-30, merged to main (owner approval): task 2 batches 1 and 2
- Monster states, family sounds, strike-frame damage, heavy-hit cap, hawk fix.
- Effects atlas, boss slam families (v2), Canva ground crack.
- Boss art for bossZ, bossT, bossR, bossG (move, strike, death).
- Thin HP bar under the feet, player flash, enemy red hurt tint.
- Removed the branch-only stress page.

## 2026-11-30: boss abilities merged, plus a sound fix (owner)
- Boss abilities: robot laser and flight, tank artillery, zombie summon, ghost cast. See docs/BOSS_ABILITIES.md.
- Sound fix: the repeated sound at the start of play.
  - The throw whoosh is quieter (0.13 instead of 0.28) and plays at most every 0.6 s (was 0.07 s).
  - No hit sound on a killing blow.
  - One death sound per kill: the family sound or the generic one, not both.
  - Hit sound throttle is 110 ms.
- Kill-streak fix (owner): the streak notification (toast, sound, voice) was repeating in crowded fights. When the streak reset and climbed back to 10, it played again every few seconds. Each threshold now plays only once per match, when the streak first passes it, with at least 15 s between notifications.
- Fix (owner): the sound that kept repeating after "Fight" was the match music files 1, 2, 3 and 5. They are drum loops that repeat every 0.9 s. In those stages the game now uses the procedural melodic music (the original synth). The menu track and the boss track are unchanged.
- The real source of the repeating sound, found by logging every sound in the first 12 s after "Fight":
  - The throw whoosh repeated every 0.8 s from the start of the match, and the throttle did not stop it. It is now removed completely.
  - The player hurt sound repeated every 0.5 s from desert heat damage. Heat damage now plays no sound.

## 2026-11-30: stop repeating background audio in matches
- Removed the match music sequencer, which cycled through the same 64 steps indefinitely after the change from recorded tracks to synthesized music.
- The menu track stops when a match starts and returns with the main menu. One-shot battle, pickup, and wave sounds still use the effects volume.
- Repeating sound effects (the owner confirmed it is the SFX, not the music): the weapon auto-fire sounds repeated with every shot.
  - Rifle, sling and sword now share one limit: at most one weapon sound every 0.65 s, at about half the volume.
  - Zap: every 0.5 s. Explosion: every 0.4 s.
  - Player hurt sound: every 0.9 s, quieter.
- The real cause (found by walking the player in the test, which earlier tests did not do): the footstep sound (Kenney pstep) played every 0.3 s while moving, from the first second of the match. Removed completely. The visual footprints stay.

## 2026-12-01: SFX rebuilt from zero (owner's final decision)
- Every old sound effect was removed from the code: the whole sfx object, the low-level effect paths (noise, crySeg, chest bell and pad, effect tones and plucks), monster sounds (mSnd), announcer voices, and footsteps. Also 121 unused sound samples (−795 KB).
- **New system:** one table SFXT and one player sPlay.
  - Every effect has a fixed sample, volume and minimum gap.
  - At most 4 effects at the same time.
  - A sound can never loop, and every sound has a forced stop.
- **The sounds kept:**
  - UI click;
  - hit, 180 ms;
  - crit;
  - block;
  - kill, 250 ms;
  - boss kill;
  - player hurt, 900 ms;
  - coin and date pickup, 500 ms;
  - powers and heal;
  - thunder;
  - chest;
  - boss roar;
  - win;
  - lose;
  - one short chime for level-up and evolve.
- **Silent now:** weapons, footsteps, monster windup and death sounds, the match-start and wave jingles, the fight voice and the other announcer voices, kill streak.
- Menu music is unchanged.
- 20 maps plus survival run with no errors. Sound log while walking for 12 s: no regular repeat.
- Owner: win and lose sounds removed completely (and the hit14 sample).
- Owner: opening map boxes in a match has no sound and no effects now: no confetti, puff, flash, shake, announcer or power sound. The power itself still activates normally.

## 2026-12-01
- Removed all sound effects completely (SFXT empty, sPlay/sChime disabled, SFX samples deleted). Menu music and visual effects kept. Do not add any sound effects until the owner asks.
- SFX re-enable batch 1/2 for isolating the repeating sound: click, equip, hit, crit, block, kill (thud for bosses), hurt, coin.
- Crit sound effect (hit10) removed permanently: owner-confirmed cause of the repeating sound. hit, block, kill still off.
- Confirmed cause of the repeating sound: player hurt SFX (hit08). Removed permanently. The earlier crit removal was a misdiagnosis.
- Restored SFX v2 (hit, crit, block, kill, date, heal/powers, thunder, chest, roar, chime) except the player hurt sound, which stays removed.
- Combat SFX (hit, crit, block, normal kill) now share one 1.5 s gate: they never repeat fast or overlap. Boss kill is exempt.
- Audio context now uses a larger output buffer (latencyHint playback) so sounds do not stutter or stick when the phone is busy during a match.
- In-match SFX limited to rare moments (boss fall, roar, powers, thunder, chest, level chime). Hit, crit, block, normal kill and date sounds removed permanently. Combat gate removed.
- Pickup sound back, quieter (every pickup, 0.5 s gap). Hit sound plays only on the first hit after 3 s without hitting.
- Weapon sounds back (sword, daggers/throw, sling, rifle, bomb, lightning) with varied samples and pitch, sharing a 0.7 s weapon gate. Monster hit sound back (3 variants, 0.5 s gap). Pickup volume halved.
- Multi-dagger throws now add a light echo (one extra layer for 2 daggers, two for 3+). Rifle uses a new synthesized realistic gunshot (rifle0/1) instead of gun0/1.
- Pickup sound now grouped by count: coins arriving together give one sound whose speed and density follow the number collected; magnet pulls play faster, never louder. No time-based gate.
- Pickup sound volume lowered by about a third.
- Damage numbers on every hit (Survivor.io style): small white bold number with dark outline above the enemy, rises and fades in 0.6 s. Crits keep the bigger yellow number. Capped at 60 on screen.
- Coffee pots now spawn spread on the map (max 3, every 14-22 s, 300-650 px from player); kill drop chance lowered from 3.5% to 1.2%.
- New field bomb pickup: max 1 on map, every 35-50 s. Walking near it (46 px) triggers a big blast (270 px) that kills all normal enemies and deals 20% max HP to bosses/elites. Screen-reader announcements included.
- Field bomb blast upgraded (owner-approved after test build): ChatGPT tank-shell flame explosion art (fbomb, 5 frames) at 1.5x radius plus 4 satellite blasts, scorch, stronger shake; kill radius 380; new layered explosion sound (bigboom0/1).
- Shop artwork from PR #13 wired into the game: 4 chests, 3 keys, ticket, coin, gem, 3 section icons, and the offer background behind the VIP carousel. Chest opening animation unchanged.
- Batch 1 (task #15): reduced-effects option; enemy shots drawn above player effects with a dark ring; loss reason on the end screen and in the voice; evolution partner shown under each weapon card with an arrow (and read by the screen reader); progress backup code in settings; ads and purchases are player-initiated only (VIP text fixed).
