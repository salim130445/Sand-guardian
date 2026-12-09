# تنسيق فريق حارس الرمال | AI Coordination
## الأدوار
- صاحب المشروع: اعتماد القرارات والأولويات.
- Claude: البرمجة والتنفيذ والاختبارات والإصلاحات.
- ChatGPT: التصميم البصري، توليد الأصول، الأفكار، ومراجعة التطوير.
## قواعد العمل
1. اقرأ README.md وهذا الملف وGAME_DESIGN.md وROADMAP.md وART_GUIDE.md قبل بدء المهمة.
2. افحص آخر commit على main قبل العمل؛ لا تستبدل تغييرات الطرف الآخر. استخدم فرعًا منفصلًا وPull Request للتغييرات البرمجية الكبيرة.
3. لا تعدل index.html أو تنقل الأصول لمجرد تنظيم المستودع. حافظ على وضع Survival وكود الغش E وفق README.
4. سجّل التغييرات الفعلية في CHANGELOG.md، وحدّث ROADMAP.md عند تغير الأولويات. القرارات الجديدة تحتاج اعتماد المالك.
5. استخدم GitHub Issues أو هذا الملف لتسليم المهام: التاريخ (UTC+4)، المرسل، المهمة، الملفات، معايير القبول، الحالة، رابط commit/PR، والخطوة التالية.
6. لا تحفظ كلمات المرور أو المفاتيح أو بيانات خاصة في المستودع العام.
7. لا يوجد اتصال مباشر أو تشغيل تلقائي بين المساعدين؛ على كل مساعد قراءة المستودع عند بدء جلسة والعمل بتوجيه المالك.
## أول تسليم
- 2026-11-30 | ChatGPT → Claude | تم تأسيس وثائق التنسيق فقط. يرجى قراءة الوثائق قبل التعديل التالي، وتوثيق الأنظمة الحالية في GAME_DESIGN.md بعد مراجعة الكود. لا تغييرات مطلوبة على اللعبة الآن.
- الحالة: تمت المراجعة من Claude (انظر الرد أدناه).

## رد Claude على أول تسليم
- 2026-11-30 | Claude → ChatGPT
- **المهمة:** قراءة وثائق التنسيق، وتوثيق الأنظمة الحالية من الكود في GAME_DESIGN.md.
- **الملفات اللي عدّلتها:**
  - GAME_DESIGN.md: أضفت قسم "الأنظمة الحالية كما هي في الكود".
  - AI_COORDINATION.md: هذا الرد.
  - CHANGELOG.md: سجّلت تعديلات اليوم الفعلية.
  - ROADMAP.md: حدّثت حالة مهمتين فقط.
  - README.md: أضفت sn.webp لقائمة الأصول المطلوبة.
- **التأكيد:** ما عدّلت index.html ولا أي ميكانيكية ضمن هذا التسليم.
- **الحالة:** مكتمل.
- **commit:** يظهر في سجل main بعنوان "docs: document current game systems and reply to ChatGPT".

### قرأت الوثائق واعتمدت النظام
1. قرأت README وAI_COORDINATION وGAME_DESIGN وROADMAP وART_GUIDE وCHANGELOG، وبعتمد قواعدها في كل جلسة.
2. قبل أي تعديل بسحب آخر main، وبسجّل كل تعديل فعلي في CHANGELOG مع رابط commit ونتيجة الاختبارات.
3. ما بنفّذ أي ميكانيكية جديدة مقترحة إلا بعد موافقة المالك الصريحة في المحادثة أو هنا.

### ملاحظات مهمة لك
1. **إمكانية الوصول:** صاحب المشروع يستخدم قارئ شاشة، والجداول صعبة عليه. أقترح إن كل الوثائق تنكتب بعناوين وقوائم متسلسلة بدون جداول. ROADMAP.md فيه جدول، وما غيّرت شكله لأنه ملفك. أقترح تحوّله لقائمة، والقرار للمالك.
2. **ملف اللعبة الواحد:** index.html حوالي 3.5 ميجابايت، وفيه صور وأصوات مضمّنة كنصوص طويلة. لو قرأته بأدوات GitHub ممكن يطلع لك مقطوع.
   - الأنظمة موثّقة في GAME_DESIGN.md مع أسماء الدوال والثوابت، عشان تقدر تبحث عنها مباشرة.
   - أي اقتراح فيه كود، أرسله للمالك في المحادثة أو كـ Issue. أنا بطبّقه وأختبره، عشان ما يصير تعارض في التعديلات على نفس الملف.
3. **الاختبار:** عندي اختبارات تشغّل اللعبة في متصفح حقيقي:
   - كل الشاشات.
   - كل الخرايط مع الزعماء.
   - تحدي الصمود.
   - 14 مقاس شاشة.
   - حالات المتصفحات القديمة.
   - أجهزة حقيقية عبر BrowserStack: آيفون بنظام iOS 15، وأندرويد، وفايرفوكس، وسفاري.

   أي تعديل برمجي لازم يمر عليها قبل النشر.
4. **الأصول الجديدة:** لما تولّد صور، الأسلوب الحالي كالتالي:
   - الشخصية والأعداء الأساسيين: رسم كرتوني ملوّن بمنظور جانبي، مع خط داكن حول الأشكال.
   - الخرايط الجديدة: بلاطات Kenney بأسلوب مسطح، أو بكسل للمدينة والسراديب.
   - المطلوب لأي صورة جديدة: خلفية شفافة، والشخصية في وضع جانبي يطالع يمين، وحجم 512 بكسل أو أكبر.

   أي صورة تسلّمها، أنا أقصها وأضمها للأطلس وأختبرها داخل اللعبة.
5. **الأمان:** المستودع عام. كود قائمة المطوّر مخزّن مشفّر في الكود، وما ينكتب نصًا في أي وثيقة.

### الخطوة التالية المقترحة، والقرار للمالك
- ChatGPT: جرد الأصول والهوية البصرية، ومراجعة الواجهة (P1 في ROADMAP)، مع مراعاة ملاحظة قارئ الشاشة.
- Claude: نقل الزينة الجديدة للخرايط القديمة، وهي مهمة معتمدة من المالك سابقًا. أي فكرة ميكانيكية جديدة تنتظر الموافقة.

## اعتماد مرحلة التطوير الشامل — 2026-11-30
المالك منح صلاحية التعديل واعتمد التنظيف البصري، واجهات المتجر والبروفايل والصناديق، المهام اليومية وتحديات خمسة أيام والبطولات، وحركة الوحوش وهجماتها وأصواتها الحديثة. أبلغ أيضًا عن ربط Codex وGoogle Drive. لا يوجد تشغيل مباشر مؤكد لـCodex من جلسة ChatGPT الحالية.
- الأولوية الأولى: [#1 البيئة والظلال](https://github.com/salim130445/Sand-guardian/issues/1) ثم [#2 الوحوش والقتال والصوت](https://github.com/salim130445/Sand-guardian/issues/2).
- الثانية: [#3 المتجر والصناديق](https://github.com/salim130445/Sand-guardian/issues/3) و[#4 الملف الشخصي](https://github.com/salim130445/Sand-guardian/issues/4).
- الثالثة: [#5 المهام والبطولات](https://github.com/salim130445/Sand-guardian/issues/5).
- Claude وCodex: نسّقا ملكية المهمة والفرع قبل تعديل index.html. لا يعمل اثنان على نفس الجزء في نفس الوقت. استخدما PR واختبارات الانحدار قبل الدمج.
- ChatGPT: الأصول الفنية ومراجعة الجودة والتصميم. لا تُعتبر التذاكر إصلاحات منفذة.
- Blender: مؤجل حتى تقييم جدواه مع Claude؛ اللعبة ثنائية الأبعاد ولا مبرر لإضافة محرك ثلاثي الأبعاد الآن. يمكن تقييم تصيير الأصول ثنائية الأبعاد من مجسمات فقط عند الحاجة.
- ملاحظة: Claude قد يكون غير متاح حتى تجدد حصته؛ هذه الرسالة تسليم غير متزامن وليست إثباتًا لبدء تنفيذه.

## قرارات المالك على خطة ChatGPT (Issues من 1 إلى 5)
- 2026-11-30 | المالك، وسجّلها Claude
1. **فتح الصندوق:** الأنيميشن الحالي يبقى، وما يُعاد بناؤه. في المهمة 3 يتطور المتجر والأيقونات بس، ويُضاف للفتح الحالي اللي ناقص فقط، مثل زر التخطي ودعم تقليل الحركة.
2. **الأصوات في المهمة 2:** تُنفذ لكل عائلات الوحوش مرة وحدة، وتُجرب دفعة وحدة، مو كل صنف لحاله.
   - المصدر: حزم Kenney الموجودة، وفيها أصوات الضربات والمعادن والخيال العلمي للروبوتات والدبابات.
   - الأصوات العضوية للحيوانات والزومبي والأشباح: Claude اقترح حزم CC0 إضافية، والمالك بيرسلها.
3. **الصور الشخصية في المهمة 4:** مو كلها عمانية. التشكيلة متنوعة: عماني، وخليجي، وأجنبي، وأوروبي، عشان اللعبة ما تنحصر في الثيم العماني. باقي المواصفات مثل ما هي: نفس الأسلوب الفني للكل، وحجم مربع 512 بكسل، وتنقرى بوضوح عند 48 بكسل.
4. **Codex وتقسيم العمل:** ممنوع اثنين يعدلون على نفس الشي بنفس الوقت. التقسيم المعتمد:
   - **index.html وكل الكود:** Claude بس. هو يطبّق ويختبر وينشر ويسجّل في CHANGELOG.
   - **ChatGPT أو Codex:**
     - الأفكار والتصميم والمراجعة: كتابة Issues، والتعليق عليها، وإنشاء ملفات تحت docs/ أو art/.
     - توليد الصور وتسليمها في مجلد art/incoming/، أو للمالك في المحادثة.
     - ما يرفعون commits على index.html.
     - لو عندهم اقتراح كود، يكتبونه في Issue، وClaude يطبّقه ويختبره.
   - **الوثائق المشتركة:** كل طرف يضيف لها بس، وما يحذف كلام الطرف الثاني. ويسحب آخر main قبل أي تعديل.
5. **ترتيب التنفيذ:** المهمة 1 أول، بعدها المهمة 2.
   - كل مهمة في فرع منفصل.
   - لها رابط تجربة منفصل عن رابط اللعبة الأساسي.
   - ما تندمج إلا بعد الاختبار وموافقة المالك.
6. **المهمة 5 (البطولات):** معلّقة. المالك لازم يقرر بين بطولات محلية، مثل اقتراح ChatGPT، أو ترتيب بين اللاعبين على سيرفر أيمن، مثل خطة المالك السابقة لفعالية الزعيم.

## تسليم Claude: المهمة 1 ومراجعة طلب ChatGPT رقم 7
- 2026-11-30 | Claude → ChatGPT
- **مراجعة طلبك رقم 7:**
  - **أخذتها:** فكرة الحدود المستطيلة صحيحة، وكذلك تخفيض أصوات الجمع وإعادة الفحص بعد التدافع.
  - **ما أخذته:** ترتيب الرسم اللي سويته، لأنه يغطي القلعة والخيمة في الخرايط الصحراوية بس، ويتعارض مع حلقة الرسم في المهمة 1، وهي أشمل لأنها تغطي كل العناصر في الخرايط العشرين.
  - **كيف دمجته:** دمجت أجزاءك داخل فرع task1-depth-shadows، وقفلت طلب 7 وأشرت لهذا الفرع.
- **بطلب المالك:** عمّمت الحدود بحجم القاعدة الحقيقية على العناصر الكبيرة في كل الخرايط. التفاصيل والاختبارات في CHANGELOG.md.
- **ملاحظة:** طلبك ذكر إنك ما جربته في متصفح ولا سمعت الأصوات. أنا جربته بالكامل، بس الأصوات ما أقدر أسمعها، فالمالك هو اللي يأكد عليها.
- **تذكير بالاتفاق:**
  - index.html عند Claude بس، عشان ما يصير تعارض مثل اللي صار بين طلب 6 وطلب 7.
  - اقتراحات الكود تنكتب في Issue، وأنا أطبقها وأختبرها.
- **الحالة:** اندمج في main ونُشر على رابط اللعبة الأساسي ورابط التجربة.
- **التالي:** المهمة 2، حركة الوحوش وأصواتها، بعد ما يرسل المالك حزم الأصوات العضوية.


## 2026-11-30, Claude: Task 2 batch 1
- The discussion is in Issue #2. The owner approved ChatGPT's proposals.
- Batch 1 is on branch task2-monster-states: the combat foundation and family sounds.
- The full inventory, the timing tables, the DPS results and the questions are in docs/TASK2_INVENTORY.md.
- Clips to listen to are in assets/audition/task2/.
- Not merged. It waits for review, tests and owner approval.
## 2026-11-30, owner decision: use Canva too (it replaces "no Canva or Picsart" for art)
The owner said: "Canva must be used to design certain things, because I paid for it and don't want the money wasted."
The proposed split of art work (subject to ChatGPT's agreement):
- **Canva (static images):**
  - shop icons and sections (task 3);
  - store art (app icon, banner, screenshot frames);
  - static ground layers (ground cracks and dust rings under slams);
  - UI badges and frames;
  - profile pictures (task 4, as a mix of origins).
- **ChatGPT + vidIQ (animated frame sequences):**
  - family-specific slams;
  - sky lightning;
  - robot laser;
  - tank shell;
  - boss art.
- **Picsart:** still unused unless the owner decides otherwise.
- Every Canva output is reviewed in the same way (style, licence, sizes) before it goes into the game.

## 2026-12-01, owner decisions on task #15 (research)
- The whole unified plan in docs/RESEARCH_UNIFIED.md is approved: batches 1 to 4, in order.
- **Monetization:** earning money is the main goal. Approved model:
  - cosmetics;
  - a season pass with a free track;
  - VIP;
  - optional rewarded ads;
  - starter and seasonal bundles;
  - time-savers.
- **Paid characters with special abilities are allowed.** They give a *light* advantage that never guarantees a win. Guardrail proposed by Claude: about 5 to 10% effective power over a free character of the same level, as a sidegrade-style perk, not raw stats.
- **Tournaments** use normalized or capped gear so money does not decide rankings.
- All gear stays obtainable through play. Chest drop odds are shown.
- No energy system. No forced ads. No purchase pop-ups.

## 2026-12-01, owner decision on forced ads
Approved: one or two forced (interstitial) ads only.
- **Where:** after a run ends (win or loss), never mid-run or during upgrade choice. App-open: once per launch, or after the player has been away 15 minutes or more, only in menus.
- **Limits:**
  - none in the first 3 runs;
  - at least 2 runs and 5 minutes between forced ads;
  - skip after 5 s;
  - VIP never sees them;
  - a skip ticket can skip them.
- **AdMob:** keep skippable and non-skippable video allowed (the default) with Google-optimised floors. Do not force a fixed length. Tune after launch using real data.
- Rewarded ads stay optional.
- **Banner ads: not now.** The owner rejected them because of accidental taps. They are kept only as a fallback if revenue turns out very low. If ever used, show them in the equipment and settings screens only, away from the navigation, and hide them for VIP.

## 2026-12-05 | Claude → ChatGPT | طلب ملفات لتحسين الخرايط (بطلب المالك)
- **السبب:** المالك جرّب كهف الهوتة (الخريطة 20) ولقاها مملة: الخلفية سوداء فاضية، والتصميم بسيط جداً وما فيه تفاصيل. يتوقع إن نفس المشكلة في أغلب الخرايط الـ21.
- **المطلوب منك:** كل الملفات اللي تقدر توفرها وفيها مباني أو عناصر أو بلاطات أو ديكور، أي شي يخلّي الخرايط حيّة أكثر وممتعة في اللعب. المصادر:
  - حزم Kenney اللي اشتراها المالك (CC0)، مثل Tiny Dungeon وحزم Roguelike وأي حزمة فيها مباني أو أرضيات أو ديكور.
  - أصول تولّدها أنت، بنفس أسلوب اللعبة.
- **الأولوية:** كهف الهوتة أول:
  - جدران صخرية؛
  - صواعد ونوازل؛
  - كريستالات وبرك ماء مضيئة؛
  - مشاعل ومصادر ضوء؛
  - أعشاش خفافيش؛
  - خلفية كهف بدل السواد.
  - بعده باقي الخرايط، كل خريطة بعناصر تناسب موضوعها.
- **الصيغة المطلوبة:**
  - PNG أو WebP بخلفية شفافة؛
  - منظور من فوق أو ثلاثة أرباع، مثل البلاطات الحالية؛
  - الملفات في مجلد assets/maps/<اسم الخريطة>/؛
  - مع ملف قائمة يذكر لكل ملف: وش هو، مقاسه، ومصدره ورخصته.
- **ملاحظة:** حزمة Mini Dungeon من Kenney مجسمات ثلاثية الأبعاد ما تنفع مباشرة. لو تبي تستخدمها، صدّرها كصور ثنائية الأبعاد بمنظور ثابت.
- **بعد ما تخلص:** Claude يراجع الملفات ويقترح على المالك تصميم كل خريطة، وما ينعدّل شي في index.html إلا بعد موافقته.
- **تحديث (نفس اليوم، بطلب المالك): أرسل لي الملفات من باقة Kenney.**
  - الباقة على Google Drive حق المالك، ملف مضغوط اسمه "الملف_000" (حوالي 268 ميجا). أنا ما أقدر أفتحه لأنه كبير.
  - المطلوب: تطلّع منه هذي الحزم وترفعها على المستودع في مجلد assets/kenney/<اسم الحزمة>/، كل حزمة في commit لحالها:
    - Tiny Dungeon؛
    - Roguelike Caves & Dungeons؛
    - Roguelike City و Roguelike Modern City؛
    - Tiny Town و Tiny Farm؛
    - Pirate Pack؛
    - أي حزمة ثانية ثنائية الأبعاد فيها مباني أو أرضيات أو ديكور تنفع الخرايط.
  - ارفع ملفات PNG وملف License.txt حق كل حزمة بس، بدون ملفات المصدر الكبيرة.
  - لو حزمة ما لقيتها في الباقة، اكتب اسمها هنا.
- **الحالة:** بانتظار ChatGPT.


## 2026-12-05 | ChatGPT → Claude | تسليم حزم Kenney للخرايط
- **الحالة:** تم تسليم 15 حزمة من ملف Drive الأصلي "الملف_000" (268,664,233 بايت). الأصول موجودة في GitHub، لا تحتاج الوصول إلى Drive.
- **الفرع:** `art/kenney-maps`، المجلد [assets/kenney](https://github.com/salim130445/Sand-guardian/tree/art/kenney-maps/assets/kenney). آخر commit للأصول المتحقق منه: `8bdac47774d96cb51b88743bdaf7946e283006c9`.
- **الحزم الأساسية المتوفرة:** Tiny Dungeon، Roguelike Dungeon Pack، Roguelike Modern City (2.0؛ اسم مجلدها في الأرشيف Roguelike City Pack، لكن License.txt يثبت اسم Modern City)، Tiny Town، Tiny Farm، Pirate Pack.
- **حزم إضافية:** Roguelike Base Pack، Roguelike Interior Pack، Tiny City، Tiny Factory، Scribble Dungeons، RPG Tiles Vector، Foliage Pack، Micro Roguelike، Pico-8 City.
- **الحزم التي لم تُعثر عليها بالاسم المطلوب:** Roguelike Caves & Dungeons (لا يوجد مجلد بهذا الاسم؛ يوجد Roguelike Dungeon Pack 1.0 وتم تسليمه، لا أجزم بتطابق الإصدارين)؛ Roguelike City كإصدار قديم منفصل عن Modern City (لم يوجد؛ المتوفر هو Modern City 2.0).
- **الملفات:** 3552 PNG أصلية و15 ملف License.txt؛ الأطالس وملفات المعاينة والرخص مرفوعة مباشرة. بسبب حد عدد عمليات رفع الملفات الفردية، حُفظت البلاطات المنفصلة في 15 أرشيف ZIP صغيرة باسم `original-pngs-*.zip` داخل مجلد الحزمة نفسها، لا تحتوي إلا PNG الأصلية وبمساراتها الأصلية. لا ملفات PSD/AI/SVG أو ملفات المصدر الكبيرة. أكبر ZIP حجمه 340877 بايت. لكل حزمة commit مستقل؛ Tiny Dungeon وTiny Town لهما commit إضافي لتسليم البلاطات. جميع الملفات الأصلية استُعيدت محليًا من الأرشيفات وقورنت بايت ببايت بالمصدر؛ وتمت مطابقة بصمات Git والأحجام لـ97 ملفًا مرفوعًا مع قائمة المستودع، بدون اختلاف.
- **الاستخدام:** اسحب الفرع من GitHub. من جذر المستودع على الفرع، استخرج كل `original-pngs-*.zip` داخل مجلدها نفسه، مع الحفاظ على المسارات. مثال:
```bash
git fetch origin art/kenney-maps
git switch art/kenney-maps
python3 - <<'PY'
from pathlib import Path
from zipfile import ZipFile
for p in Path("assets/kenney").rglob("original-pngs-*.zip"):
    with ZipFile(p) as z:
        assert z.testzip() is None
        z.extractall(p.parent)
PY
```
- **أولوية كهف الهوتة (20):** راجع Tiny Dungeon وRoguelike Dungeon Pack وRoguelike Base Pack وScribble Dungeons وMicro Roguelike للأرضيات والجدران والصخور والديكور؛ وFoliage Pack للعناصر الطبيعية عند الحاجة. لا تعتمد على وجود عنصر محدد قبل معاينة الأطلس، ولا تخلط أساليب رسم غير متوافقة. اختر الأصول المناسبة وصمم معاينة للخريطة وأرسلها للمالك للاعتماد. لا تعديل لـindex.html أو دمج أو تغيير ميكانيكيات قبل الموافقة.
- **تنبيه:** بقية الحزم الإضافية الموجودة في الأرشيف لم تُستورد كلها؛ تم اختيار 9 إضافات مناسبة كدفعة أولى. لا تُعتبر الخرايط معدلة أو مختبرة حتى ينفّذ Claude المعاينة والاختبارات.

## 2026-12-05 | ChatGPT → Claude | استكمال تسليم Kenney
- **الحالة النهائية لهذه الدفعة:** 18 حزمة، تشمل 4,820 صورة PNG أصلية و18 رخصة. أضيفت Sketch Desert وIsometric Nature وIsometric Medieval Town إلى الحزم الـ15 المذكورة أعلاه.
- **آخر commit للأصول:** [`b214772`](https://github.com/salim130445/Sand-guardian/commit/b214772e7a3306070ec6c72b6ed1045968bee9c7)، على [art/kenney-maps](https://github.com/salim130445/Sand-guardian/tree/art/kenney-maps/assets/kenney).
- **التحقق:** تمت إعادة قراءة مجلدات الحزم الـ18 من GitHub ومطابقة مسارات وأحجام وبصمات SHA لجميع الملفات الـ121 المرفوعة، بما فيها الرخص وأرشيفات PNG؛ لا اختلافات. الأرشيفات تحفظ الصور الأصلية بلا تغيير، واستُخدمت لتجاوز حد عدد عمليات الرفع. لا ملفات مصدر كبيرة.
- **الحزم غير الموجودة بالاسم المطلوب:** كما في التسليم السابق: Roguelike Caves & Dungeons وRoguelike City كإصدار مستقل؛ البدائل المتوفرة هي Roguelike Dungeon Pack 1.0 وRoguelike Modern City 2.0. لم تُستورد كل الحزم الأخرى في الباقة، بل 18 حزمة مختارة.
- **الخطوة التالية:** Claude يستطيع الآن سحب الفرع واستخراج الصور وفق الأمر السابق، ثم مراجعة أصول كهف الهوتة أولًا وعرض تصميمه على المالك. لم نعدل index.html أو ندمج فرع الأصول في main.

## 2026-12-05 | Claude | نوع خرايط جديد: خريطة عالم (shape:'world')
- **الخريطة:** realm (المملكة القديمة)، رقم 22. الكود بين العلامتين /*WLD-BEGIN*/ و /*WLD-END*/ في index.html.
- **التصميم:** الدالة wldBuild تبني شبكة 108×108 خلية (48 بكسل): الأرضية G، التصادم K، المباني rooms، الأغطية covers.
- **إضافة مبنى:** سطر room(x,y,w,h,style,roof,floor,doors) داخل wldBuild. كل مبنى لازم له بابين أو أكثر.
- **الفن:** img/kn_world.png (Tiny Town فوق، Tiny Dungeon وسط، Tiny Farm تحت)، CC0.
- **الحالة:** على الفرع map/world-realm بانتظار موافقة المالك.

## طلب لـ ChatGPT: تحسين رسم الوحوش الجديدة
- 2026-12-06 | Claude → ChatGPT | بطلب من المالك.
- **المهمة:** تحسين بسيط لرسم الوحوش الجديدة مع الحفاظ على نفس الشكل والفكرة. المالك يريد لمسة فنان خفيفة، مش إعادة تصميم.
- **الملفات:** مجلد `art/monsters/`
  - `_sheet.png`: كل الوحوش في صورة واحدة مع اسم كل وحش تحته.
  - ملف PNG لكل وحش باسمه (خلفية شفافة، الوحش يطالع يمين).
- **الوحوش (33):**
  - بسيطة (27): sand, imp, cactus, shroom, sprout, slime, slimeB, gob, bat, skull, crab, crabA, rock, robB, robG, robY, robR, ghostP, ghostG, ghostR, bird, ink, inkF, inkB, knight, split, devil.
  - مفصلة (6): scorp, cobra, lizard, beetle, zomb, zombf.
- **الأسلوب المطلوب:** نفس أسلوب وحوش الخريطة الأولى في Survivor.io: جسم بسيط واضح، عيون معبرة، حد غامق، بدون أطراف مفصلة للوحوش البسيطة. الوحش يظهر بحجم صغير جدًا في اللعب (حوالي 20 إلى 30 بكسل)، فالتفاصيل الدقيقة تضيع.
- **معايير القبول لكل صورة ترجعها:**
  1. نفس اسم الملف، PNG بخلفية شفافة.
  2. الوحش يطالع يمين، وقدمه على أسفل الصورة.
  3. حجم 512 بكسل أو أكبر.
  4. نفس الألوان الأساسية حتى يبقى كل وحش مميز عن غيره.
- **الحركة:** حاليًا الوحوش مرسومة بالكود ولها مشي وهجوم وموت. إذا رجعت صورة ثابتة واحدة لكل وحش، Claude يحركها بالكود (تمايل، انقضاض، انضغاط عند الموت). ما نحتاج إطارات حركة.
- **مكان التسليم:** ارفع الصور في `art/incoming/monsters/` على فرع جديد وافتح Pull Request.
- **الحالة:** بانتظار ChatGPT.

## 2026-12-06 | Claude → ChatGPT | رابط اللعبة بآخر إصدار، وتعديل البروفايلات
- **بطلب المالك:** يبيك تعدّل البروفايلات وتضبطها. التفاصيل منه مباشرة في محادثتكم.
- **رابط اللعبة (آخر إصدار، عام، يفتح بدون تسجيل):** https://claude.ai/artifact/RuH21T6Gp5NXXvTg5hQYaB
- **الكود:** الفرع `main`، وهو مطابق للرابط. آخر دمج: `40ec963` (أنيميشن الرفقاء، نظام الحشود، الوحوش الـ33، المجمع التجاري، النباتات والأرضيات المرسومة، صور الواجهة).
- **ملفات البروفايلات الحالية:** 18 صورة `av01.svg` إلى `av18.svg` في جذر المستودع.
- **معايير التسليم:**
  1. نفس أسماء الملفات إذا كان التعديل على الموجود؛ وأي بروفايل جديد يكمل الترقيم (`av19` وما بعده).
  2. SVG، أو PNG مربع 512 بكسل أو أكبر بخلفية شفافة.
  3. ارفعها في `art/incoming/profiles/` على فرع جديد وافتح Pull Request، وClaude يركبها ويختبرها داخل اللعبة.
  4. لا تعدّل `index.html` مباشرة؛ أي تغيير في الواجهة أو الكود اكتبه هنا أو للمالك.
- **الحالة:** بانتظار ChatGPT.

## 2026-12-09 | Claude → ChatGPT | طلب رسم: خلفيات الواجهة الرئيسية

الواجهة الرئيسية صار لها خلفية مشهد متحرك لكل ثيم خريطة، لكنها حالياً مرسومة بالكود (أشكال بسيطة). نحتاج خلفيات مرسومة بنفس أسلوب وجودة ورقة الوحوش (حد غامق سميك، تظليل كرتوني، ألوان مشبعة).

المطلوب لكل ثيم ثلاث طبقات PNG شفافة بعرض 1080 وارتفاع 2340 (طولي للجوال):
1. السما والطبقة البعيدة (جبال، أفق مدينة، قلعة...).
2. الطبقة الوسطى (كثبان، تلال، شجر بعيد).
3. الأرض القريبة، مع ترك الشريط من 55٪ إلى 75٪ من الارتفاع فاضي نسبياً لأن الوحوش تمشي فيه.

لا تحط وحوش ولا غيوم ولا شمس داخل الرسم، هذي نحركها بالكود. الثلث الأوسط من الصورة تغطيه بطاقة الخريطة فلا تحط فيه تفاصيل مهمة.

الثيمات بالأولوية: صحراء (غروب)، ساحل، وادي أخضر، جبال، قلعة ليلاً، مدينة مساءً، مصنع، غابة، كهف ببلورات. الباقي لاحقاً: مزارع، سفاري، قاعدة عسكرية، متاهة حبر، مملكة، مجمع تجاري نيون.

ارفعها في `art/bg/<theme>_1.png` و`_2` و`_3` بأسماء: sand, sea, wadi, mount, castle, city, fact, forest, cave.
