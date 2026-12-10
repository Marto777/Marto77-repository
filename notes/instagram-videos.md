# Запазени видеа и публикации от Instagram

Записано на 2026-12-04. Съдържанието е извлечено автоматично от самите видеа
(говор + текст на екрана). Имената на инструментите и твърденията са такива,
каквито ги казват авторите — не са проверявани отделно.

---

## 1. Claude Code: Аматьор vs Про — 5 плъгина

- **Линк:** https://www.instagram.com/reel/DgfayvOgaFn/
- **Език:** български
- **Дължина:** ~51 сек
- **Формат:** един човек играе две роли — „Аматьор" (пита) и „Про" (отговаря)
- **Тема:** 5 плъгина/инструмента за Claude Code, за да не удряш лимитите и да не губиш контекст

### Петте плъгина

| # | Име | Какво прави (според видеото) |
|---|-----|------------------------------|
| 1 | **Free LLM API** | Като удариш лимита, те прехвърля на безплатен модел и задачата не спира по средата |
| 2 | **Strix** | Атакува собственото ти приложение като хакер, показва къде са дупките и как да ги оправиш |
| 3 | **Claude-Mem** | Помни всяка твоя сесия — не обясняваш контекста отново |
| 4 | **Agent Reach** | Чете интернета вместо теб, включително Reddit и X |
| 5 | **Claude Code Setup** (официален, от Anthropic) | Сканира проекта ти и ти казва какво да добавиш |

### Транскрипт

| Време | Кой | Реплика |
|-------|-----|---------|
| 00:00 | Аматьор | Как така Claude ти бачка цял ден, а моят удря лимитите за 10 минути? |
| 00:04 | Про | Защото го ползваш грешно, слагаш му пет плъгина и става звяр. |
| 00:08 | Про | Първият е Free LLM API. Като удариш лимита, те прехвърля на безплатен модел и продължаваш. |
| 00:13 | Аматьор | Значи няма да спира насред задачата? |
| 00:15 | Про | Точно така. Вторият е Strix. Атакува собственото ти приложение като хакер и ти показва къде са дупките. |
| 00:21 | Аматьор | И ми казва как да го оправя? |
| 00:23 | Про | Да, а третият е Claude-Mem. Помни всяка твоя сесия и никога повече не му обясняваш. |
| 00:29 | Аматьор | А, най-после помни. |
| 00:30 | Про | А четвъртият е Agent Reach. Чете интернета вместо теб, дори Reddit и X. |
| 00:35 | Аматьор | Значи спирам да копирам нишки от Reddit като през 2015? |
| 00:39 | Про | И последният е официален от Anthropic, Claude Code Setup. Сканира проекта ти и ти казва какво да сложиш. |
| 00:46 | Аматьор | Малко е страшно, откъде ли ги взема? |
| 00:48 | Про | Напиши „ПЛЪГИН" и ще ти ги пратя и петте. |

### Текст на екрана

- Банер: `CLAUDE CODE: АМАТЬОР vs ПРО`
- Значки: `1/5 FREE LLM API`, `2/5 STRIX`, `3/5 CLAUDE-MEM`, `4/5 AGENT REACH`, `5/5 CLAUDE CODE SETUP`
- Финал: `ВСИЧКИ 5 ПЛЪГИНА` + коментар `ПЛЪГИН`

### Забележка

Видеото не дава линкове — авторът ги праща при коментар „ПЛЪГИН".

---

## 2. Claude can now run Blender for you

- **Линк:** https://www.instagram.com/reel/Df2bvRpgAvE/
- **Език:** английски
- **Дължина:** ~37 сек
- **Тема:** Claude строи 3D сцени директно в Blender по текстово описание, безплатно

### Какво е нужно

1. **Blender**, отворен.
2. **MCP for Blender** (BlenderMCP) — безплатен add-on, който свързва Claude с Blender;
   в панела му се натиска `Start MCP Server`.
3. **Blender Skills** — `github.com/arjun988/blender-skills` — 94 безплатни skill-а
   за Claude Code, Cursor, Kimi и Codex („Senior Technical Art team").

### Как работи

1. Описваш сцената с думи (напр. новия си магазин преди да го построиш, или 3D модел на продукт).
2. Skill-ът **Director** (`blender-director`) анализира, прави план и раздава задачите на специалисти:
   - `blender-modeler` — строи модела
   - `texture-workflow` — текстури
   - `lighting` + `camera-cinematography` — осветление и камера
   - `qa-review` — проверява работата преди експорт (имена, чеклист, скрийншоти)
3. Claude изпълнява реален код в Blender, докато гледаш.

### ⚠️ Важно

**Запази файла си първо** — Claude изпълнява реален код вътре в Blender.

### Примерни промптове от видеото

- `Make a scene in Blender where there's a dragon standing next to a pot of gold.`
- `In my Blender scene, create a beach vibe. Let there be 1) Sky HDRI image 2) some nice sandy ground 3) some rocks and shrubbery`

### Транскрипт (оригинал)

> Claude can now run Blender for you. So you just describe a 3D scene and it builds it.
> And the whole setup is free.
>
> No need to know 3D, guys. Claude does the work inside Blender while you watch.
>
> There's just one thing to do first. Blender Skills gives Claude 94 free skills, so it
> works like a senior 3D artist. You just need Blender open and one add-on that connects it.
>
> So you describe what you want, like your new shop before you build it, or a 3D model of
> something you sell. Then the Director skill plans the whole job and hands each part to a
> specialist: one builds the model, one does the textures, and one sets the lighting and the
> camera. Plus, it checks its own work before it exports.
>
> And that one thing: save your file first, because it runs real code inside Blender.
>
> Follow me and comment 'BLENDER' and I'll send it to you directly.

### Skill-ове, показани на екрана (част от 94-те)

`blender-director`, `blender-modeler`, `hard-surface`, `prop-artist`, `vehicle-artist`,
`environment-artist`, `vegetation-artist`, `character-artist`, `creature-artist`,
`character-archetypes`, `sculpting`, `retopology`, `uv-overview`, `materials`,
`texture-workflow`, `hair-groom`, `cloth-sim`, `geometry-nodes`, `lighting`,
`camera-cinematography`, `rendering`, `compositing`, `animation`, `rigging`, `vfx-fx`,
`physics-sim`, `procedural-modeling`, `scene-assembly`, `set-dressing`,
`asset-optimization`, `usd-pipeline`, `collision-proxy`, `export-pipeline`,
`unity-export`, `unreal-export`, `godot-export`, `qa-review`

---

## 3. Claude промптове за YouTube канал от нулата (карусел, @razvanpb)

- **Линк:** https://www.instagram.com/p/DggIApXkayU/
- **Записано на:** 2026-12-10
- **Автор:** Razvan Paraschiv (@razvanpb)
- **Формат:** карусел със снимки (13 слайда), английски
- **Тема:** промптове за Claude, с които се води „faceless" YouTube канал

> ⚠️ Успях да изтегля само **слайдове 1–10 от 13**. Слайдове 11–13 (вероятно промптове 9+
> и призив за действие) липсват — трябва да се допишат ръчно.

### Твърдението на автора (слайдове 1–2)

- „Claude can turn a brand new YouTube channel into a 6-figure business from scratch if you know what to ask it."
- Faceless канал от $0 до **$32k приходи за под 6 месеца**, „handled mostly by Claude".
- На скрийншота: 5.6M гледания, 397.4K часа гледане, +30.9K абонати, $32,088.90 приходи
  (юни – ноември 2026).
- CTA: коментар „TOOLS" за списъка с промптове.
- Числата са от публикацията — не са проверени.

### Промптовете (дословно)

Сложи своите данни на мястото на `[...]`.

#### Промпт 1 — Niche Score
Оценява идея за ниша по RPM, конкуренция и идеи, преди да започнеш.

```text
I want to start a faceless YouTube channel in the niche: [NICHE]. Before I invest any
time or money, score how worth pursuing it really is.

Rate it on 5 factors, 1 to 10, with a short reason for each:

1. Monetization ceiling: CPM range, sponsor categories, affiliate potential.
2. Audience size & search demand: is there enough steady volume for 2 to 3 videos a
   week?
3. Competition: are the top channels beatable or locked in?
4. Longevity: evergreen or trend dependent?
5. Production difficulty for a solo faceless creator.

Then give me a total out of 50, a one line verdict on whether to enter, the single
biggest risk of building here, and one underserved angle a new channel could
realistically own within 6 months of consistent posting.
```

#### Промпт 2 — Competitor DNA
Разглобява формулата на топ канал, за да направиш по-добра версия.

```text
Analyze this YouTube channel: [CHANNEL NAME / URL]

Reverse engineer exactly why it works so I can build a sharper competitor. Be
specific, not surface level.

Content format: average video length, the structure from open to close, pacing, and
whether production stays consistent or varies.

Title formula: study the top 10 videos by views and find the exact repeating pattern.
What emotional trigger, what format, and what words keep showing up.

Thumbnail strategy: color palette, faces vs objects, text overlay style, the dominant
emotion, and how consistent the visual brand is.

Finish by naming one clear content gap: a topic, angle, or format this audience wants
but is not getting. That gap is my entry point. Deliver it all as a structured
channel DNA report.
```

#### Промпт 3 — Title Generator
10 заглавия с висок CTR по доказани ъгли.

```text
Write 10 YouTube titles for this concept: [VIDEO CONCEPT]

Engineer every title purely for click through rate, using this mix:

- 2+ curiosity gap titles that withhold one critical detail
- 3+ number based list titles
- 2+ high stakes titles where something big is lost or at risk
- 1+ story title built around a specific person or event
- 1+ contrast title that sets up an outcome the viewer would not expect

Rules: every title must be fully deliverable, 6 to 12 words, and at least 3 must open
with a number.

Then pick the single strongest title, explain in one sentence why it wins on CTR, and
describe the thumbnail that pairs with it in 2 to 3 sentences.
```

#### Промпт 4 — Hook Script Builder
Първите 60 секунди от сценария, за максимално задържане.

```text
Write the first 60 seconds of a voiceover script for a YouTube video titled: [TITLE]

Engineer the hook to hold viewers through the first minute, where most drop off
happens. Follow this exactly:

0 to 5s: open with the single most extreme or counterintuitive fact in the video. It
must match the thumbnail exactly, with zero disconnect between click and content. No
greeting, no intro, no music cue.

5 to 20s: escalate with a specific detail, number, or story beat that deepens
investment and makes leaving feel like a loss.

20 to 40s: tease the full payoff. Tell them exactly what they will discover by
staying. Be specific, because vague promises lose people here.

40 to 60s: plant a second hook. Drop a contradiction or open question that resets
curiosity and makes stopping feel uncomfortable.

Write clean, direct voiceover narration where every sentence pulls into the next.
```

#### Промпт 5 — Script Ghostwriter
Пълен voiceover сценарий, изграден за задържане.

```text
Write a complete voiceover script for a YouTube video titled: [TITLE]

Build it across 4 phases. Do not deviate, and do not pad any phase beyond what the
content needs.

Phase 1, hook (first 60 seconds): open with the most surprising fact, match the
thumbnail within 5 seconds, and make leaving feel costly.

Phase 2, setup (minutes 1 to 3): establish the context. Who is involved, what the
stakes are, and why it matters to someone who knew nothing before clicking. Build
enough grounding that they genuinely care what happens next.

Phase 3, core (minutes 3 to 9): escalate in stages. Include at least one reframe or
twist at the midpoint that changes how they understand everything so far. End each
segment on a mini hook into the next.

Phase 4, payoff (final 2 minutes): resolve the central tension, then close on one
unexpected fact or perspective shift that makes the video feel complete. No generic
summary, no call to action dressed up as a conclusion.
```

#### Промпт 6 — Thumbnail Brief
Точно задание за thumbnail, по което дизайнер може да работи.

```text
Create a complete thumbnail design brief for a YouTube video titled: [TITLE]

Cover every element a designer needs:

Background: the recommended environment (solid color, blurred scene, graphic
treatment, or image type) and why it serves the click.

Foreground: the primary subject, its placement and scale, and how it creates tension
against the background.

Text overlay: the exact words (4 words max), the font weight and placement, and why
that phrasing earns the click.

Emotion: the single dominant emotion it must trigger at a glance, and one line on how
the design achieves it. Pick from curiosity, shock, nostalgia, desire, fear, or
disbelief.

Color palette: 2 to 3 colors with hex codes, each labeled dominant or accent, with
enough contrast to stand out in a busy feed.

CTR risk: one common mistake that quietly kills click through rate on this type of
thumbnail, and why it fails.

A/B variants: 2 alternative versions, each testing one hypothesis about what drives
the click.
```

#### Промпт 7 — 30 Day Upload Planner
Стратегически календар за първия месец на нов канал.

```text
Create a full 30 day upload calendar for a brand new faceless YouTube channel in the
niche: [NICHE]. Frequency: [2 to 3 videos per week].

For every video include the upload day and week number, a working title tuned for CTR
or search depending on its role, the format (list, story, explainer, comparison, or
case study), the main keyword targeted, and that video's strategic purpose in the
month.

Structure it with intention. The first 4 videos establish what the channel is and
build trust, these are foundations, not viral swings. From week 2, alternate SEO
anchored videos targeting stable search with higher risk entertainment first videos
that can go viral. At least 1 video a week must target a keyword with steady monthly
search, not trend appeal.

Close with a note naming the single video with the highest breakout ceiling, why it
has that potential, and what would need to go right for it to overperform.
```

#### Промпт 8 — Channel Identity
Позициониране, тон и творческа посока на нов канал.

```text
Define the complete brand identity for a new faceless YouTube channel in the niche:
[NICHE]. This is the creative brief every production decision will reference.

Positioning: one sentence on who the channel is for, what it reliably delivers, and
what makes it meaningfully different from the channels already leading this niche.
Make it read like a sharp brief, not a mission statement.

Tone of voice: 3 precise adjectives. Then name one tone the channel must avoid and
why it would repel this audience.

Target viewer: describe the core viewer in detail. Age range, how they find and watch
YouTube, what else they watch, what they are not getting there, and what would make
them subscribe after one video.

Recurring series: propose one series that could run 50+ episodes without wearing
thin. Give the premise in 2 sentences, the episode title formula, and why it
compounds subscriber loyalty over time.
```

#### Слайдове 11–13
Не са изтеглени — допиши ги ръчно.

### Предложен ред на използване (моя бележка, не е от публикацията)

1 Niche Score → 2 Competitor DNA → 8 Channel Identity → 7 30 Day Planner →
за всяко видео: 3 Title → 6 Thumbnail → 4 Hook → 5 Script.

---

## 4. Weplod.io — автоматичен „клипинг" (реклама)

- **Линк:** https://www.instagram.com/reel/DgwZL3phZ64/
- **Записано на:** 2026-12-10
- **Дължина:** ~31 сек, почти без говор (смях, възклицания и думите, на които човекът натиска)
- **Какво е:** рекламно видео за сайта **Weplod.io**. Човек с филтър за „шокирано лице" минава
  през регистрацията в сайта на телефона си.
- **Hook (текст на екрана):** `46 years of 9-5 for THIS?? 😭💀`

### Какво обещава услугата

Следи избран YouTube канал 24/7. Когато каналът качи ново видео, услугата го сваля, намира
„най-виралните моменти", реже ги, слага субтитри и ги публикува автоматично от твой акаунт.

### Стъпките при регистрация (както са показани)

1. **Цел за приход на месец** — плъзгач от $500 до $20,000 (във видеото: $12,500).
2. **Ниша** — Sports / Gaming / Streamers / Animation („Works with any YouTube channel").
3. **Канал** — Football / Basketball / UFC / Other (избран: Football).
4. **Стил на субтитрите** — Clean / Neon / Italic / Highlight (избран: Neon).
5. **Автоматизация** — New video detected → Downloading → Finding viral moments →
   Editing & captions → Posting automatically.
6. **Платформа** — TikTok / Instagram / YouTube Shorts (избрана: TikTok).
7. **Клипове на ден** — 3 / 5 („Most popular") / 10 (избрани: 5).
8. **Резултат** — „Your monthly potential": **$16,880/мес.** (135% от целта),
   149 клипа/месец, 74 спестени часа, 1 акаунт. Бутон `Launch Auto-Clipper`.

### Мои бележки (не са от видеото)

- Сумата от **$16,880 е изчислена от самия сайт по време на регистрацията**
  („Based on average creator rewards"), а не е реално изкаран приход. Видеото не показва
  нито цената на услугата, нито реални плащания.
- Услугата реже и качва **чуждо съдържание** (футболни канали и т.н.). Това може да наруши
  авторски права и правилата на платформите. Акаунтът може да бъде спрян, а
  монетизацията — отказана, освен ако каналът изрично не плаща за клипове
  (т.нар. clipping програми).
- Не съм проверявал дали сайтът е надежден.

---

## 5. YouTube Shorts с Claude + OpenArt („$40k на месец")

- **Линк:** https://www.instagram.com/reel/DgwQPkOJmbz/
- **Записано на:** 2026-12-10
- **Език:** английски
- **Дължина:** ~88 сек
- **Тема:** Claude се свързва с OpenArt чрез MCP connector, прави AI Shorts по трендове и
  те се качват в YouTube

### Стъпките (както са във видеото)

1. В Claude: **Settings → Customize → Connectors → Add custom connector**
   (във видеото: Plugins → Add custom connector).
2. Отиди на **openart.ai/claude** и копирай линка за connector-а:
   - Name: `openart`
   - URL: `https://mcp.openart.ai/mcp`
3. Постави го в Claude.
4. Намери трендова тема в YouTube Shorts. Във видеото: **GTA 6** и **Roblox**
   (показани са Shorts с 9.8M, 15M и 10M гледания).
5. Направи скрийншот на YouTube страницата с тези видеа и го дай на Claude с промпта:
   ```text
   using openart make me a "in this town" roblox short
   ```
6. Свали готовото видео и го качвай многократно в YouTube Shorts.

### Твърденията на автора

- Изкарва **$40,000 на месец**, а преди е бил чистач.
- На екрана: банково приложение със спестявания **$255,046.57** и YouTube Studio с
  приблизителен приход **$15,967.88**.
- Цитира, че „YouTube плаща $1,250–4,000 на 1 милион гледания (медиана ~$2,300)".
- Hook: `leaking the cheat code to become a millionaire in 2027`
- CTA: коментар **„GUIDE"** за безплатно ръководство.

### Транскрипт (оригинал)

> I've been making $40,000 a month for the past few months now. And if you're seeing this
> video, you're gonna be the first millionaire in your family. Like it feels insane, bro. I
> used to be a janitor. So, how do I know you're gonna be the first in your family? Well,
> number one, you haven't skipped this video yet, and two, Instagram doesn't just recommend
> these kind of videos to anybody. So I'm gonna show you a step-by-step on how I do it, and I
> don't want anything from you, I just want you to listen for free.
>
> So the first thing you're gonna do is go to Claude, click Plugins, and add Custom
> Connector. Then you wanna go to openart.ai/claude. There's gonna be a link there that
> you're gonna wanna copy and then put back into Claude. Now you can get Claude to do pretty
> much anything for you.
>
> And you obviously want to capitalize on what's trending right now, so currently there's
> GTA 6 and Roblox. So for example, if you look at these channels, they get millions of
> views. And if you didn't know, YouTube pays bank per million views. So now just screenshot
> the YouTube page and type in this exact prompt, and it'll make you something like this.
> Now all you have to do is just post it a bunch of times on YouTube and see all those views
> come in.
>
> If you're still a little bit confused, I do have a free step-by-step. So if you want it,
> comment GUIDE and I'll send it over to you.

### Мои бележки (не са от видеото)

- **Цифрата $1,250–4,000 на милион гледания е за дълги видеа, не за Shorts.** Shorts
  обикновено носят много по-малко, от порядъка на няколко десетки долара на милион
  гледания. Shorts с 10M гледания едва ли носят по $20k+.
- Скрийншотите на банкова сметка и приходи не доказват, че парите са дошли от този метод.
  Реалната цел на видеото е да събере коментари „GUIDE".
- Ако качваш едно и също или масово правено AI съдържание „много пъти", рискуваш
  YouTube да откаже монетизацията. Политиката срещу повторно използвано и неавтентично
  съдържание е насочена точно към това.
- Свързването на Claude с OpenArt чрез custom connector е полезна част за генериране на
  изображения и видео. Не съм проверявал дали адресът `mcp.openart.ai/mcp` работи.

---

## 6. Бърза монетизация с дълги „sleep lore" видеа + produce.so

- **Линк:** https://www.instagram.com/reel/DgYjY0hy99P/
- **Записано на:** 2026-12-10
- **Език:** английски
- **Дължина:** ~61 сек
- **Тема:** как авторът монетизира YouTube канали бързо с много дълги видеа и AI софтуер

### Методът (както е описан)

1. **Формат:** много дълги видеа за заспиване — напр. `4 Hours of Gravity Falls Lore To Fall
   Asleep To` (пример: канал **PineHat**, @PineHat, ~11.6k абонати). Видеата са с анимация и
   motion design.
2. **Защо работи според него:** изискванията за монетизация са **4,000 часа гледане +
   1,000 абонати**. При толкова дълги видеа часовете се събират много преди абонатите.
3. **Абонатите:** след 4,000 часа и стабилни гледания той **купува („ботва") абонатите** от
   SMM панел (на екрана: **smmflare.com**) и кандидатства за монетизация. Твърди, че никога
   не е бил отказан.
4. **Производство:** със собствения си софтуер **produce.so** — готови редактирани видеа с
   motion design, ElevenLabs гласове (v4), Niche Finder, thumbnails, идеи за видеа.

### Числата на екрана (в австралийски долари)

- RPM: **A$24.29** на 1,000 гледания
- 90 дни: **A$21,670.47** приблизителен приход, 892.4k гледания
- 28 дни: **A$6,083.83**
- Дневни пикове: A$382.65, A$239.11, A$240.03

Текст на екрана: `getting monetised is easy as fk 😅🇦🇺`, накрая
`comment CREATE for software access 👇`.

### Транскрипт (оригинал)

> Okay, this is how I get monetised quick as fuck on YouTube. And I don't know why more
> people don't talk about how easy this really is.
>
> Okay, so this is the style of content that I post. Four hours of a specific TV show to
> fall asleep to. And as you guys know, the requirements are 4,000 watch hours and 1,000
> subscribers. What people don't realise is, because I make videos that are so long, I hit
> the watch hour requirement way before the subscribers.
>
> And you can see here, I'm paid $24 per thousand views, so waiting for those subs would be
> unrealistic. I mean, I'd literally be losing thousands of dollars.
>
> And what nobody talks about is you can literally just bot the subscribers. I know it
> sounds crazy, why the fuck would you bot subs? You can bot subs because it doesn't affect
> the views or the geography in which your videos are shown to. What we do is, once we hit
> 4,000 watch hours and we have consistent views coming in, we just bot the subscribers and
> then apply for monetisation. And we've never not been approved on any channel that we've
> done this on.
>
> Not to mention, I have my own software that creates the fully edited videos for me, fully
> motion-designed. And then it also gives me free ElevenLabs, the entire voice generator,
> niche finding, thumbnails, video ideation, everything.
>
> If you guys want access to this software and my YouTube playbook, comment the word
> 'CREATE', I'll send them both.

### Мои бележки (не са от видеото)

- ⚠️ **Купуването на абонати е изрично забранено от YouTube** (политиката срещу фалшиви
  ангажименти). Последствията могат да са изтриване на абонати, отказ или спиране на
  монетизацията, дори закриване на канала. Това, че при него „минава", не значи, че е
  безопасно. Не препоръчвам тази стъпка.
- Полезната част е **идеята за формата**: дълги видеа за заспиване по популярен сериал
  събират часове гледане бързо и могат да имат висок RPM. Внимавай с авторските права,
  ако ползваш кадри или персонажи от сериала.
- Видеото всъщност рекламира собствения му софтуер (**produce.so**). Не съм проверявал
  нито софтуера, нито числата.

---

## 7. Автоматизирани TikTok Shop видеа: Claude да построи „двигател"

- **Линк:** https://www.instagram.com/reel/DgWY64kIypP/
- **Записано на:** 2026-12-10
- **Език:** английски
- **Дължина:** ~110 сек
- **Автор:** @oogwaybusiness (Instagram и TikTok); TikTok акаунтът на екрана е `meesteroogway`
- **Тема:** автоматично правене и публикуване на TikTok Shop видеа (фото карусели) за
  афилиейт комисиона, без да се харчи много от лимита на Claude

### Основната идея

Ако Claude прави всяко видео сам, това изяжда много от лимита ти. Затова накарай Claude да
**напише Python скриптове („двигател")**, които вършат повтарящата се работа без Claude.
AI се ползва само там, където трябва решение. Изграждането отначало струва лимит, после
спестява много. Важи за всеки проект, не само за TikTok.

### Стъпките

1. **Проучване:** сайтове, които следят TikTok Shop, показват най-продаваните продукти в
   твоята държава (за деня или седмицата) и най-успешните видеа за даден продукт. Свързваш
   ги с Claude. На екрана: „Top Selling TikTok Shop Products in the Netherlands". Името на
   сайта не се казва. Можеш да питаш Claude да ти намери такива сайтове за твоя проект.
2. **Изображения:** Claude сам не прави такива снимки, но **пише промптовете и насочва
   ChatGPT или Google („Omni")** да правят реалистични снимки на модели с продукта.
   Примерът на екрана е чанта Cabau.
3. **Двигателят:** скриптове като `generate.py`, `inspect_clip.py`, `assemble.py` правят
   изображенията, проверяват ги, сглобяват карусела, слагат надписи и публикуват
   автоматично.
4. **Публикуване:** карусели в TikTok с текст, напр.
   *„Santa can u please give me a man this Christmas dressed like this"*.

### Твърденията на автора

- „5k тази седмица, напълно автоматично". На екрана: 9M гледания, +204 последователи,
  **$4,934.23 est. rewards** за 7 дни.
- **$20–30k на месец** комисиони от TikTok Shop.
- Не споделя двигателя си, но обещава безплатни уроци в профила си.

### Транскрипт (оригинал)

> Thank you, Claude and ChatGPT. I just made 5k this week fully automated, while barely
> spending any usage. And in this video, I'm going to teach you how you can do it as well.
>
> What I do: I make TikTok Shop videos that sells products. This is all the content it makes,
> and it automatically posted, obviously with captions.
>
> The problem: if Claude does this automatically, it's going to cost a lot of usage. But if
> you teach Claude to create an engine that does this for you by creating Python scripts, it
> costs zero usage. This can be done for every project that you do.
>
> But before Claude can start, it has to know what works and what sells. Good thing you have
> websites like these that track everything that you can connect with Claude. This site shows
> you the best-selling products in your country from this week or daily. And they also show
> you the best-performing videos in your country or in different countries for the same
> product that you're looking for. And whatever you build, you can ask Claude to find your
> websites like this that will help you with your project.
>
> Once you have that data, it's time to build. Claude can't build images like this, but it
> can use ChatGPT or Google Omni to do. Claude can direct them to make really realistic
> pictures like these by doing the proper prompting. But doing all these steps, it costs
> Claude a lot of usage unless you create the engine. So instead of telling Claude "do
> everything", make it create an engine that does everything without needing Claude in the
> future. Well, at least not for everything, but some things like decision-making does need
> AI to be done proper.
>
> Now, in the beginning, it will cost usage to build this, but in the future, it will save
> you so much, especially if you keep consistently using your project. This is how I make
> consistent 20 to 30k a month commission on TikTok Shop.
>
> Now, I'm not going to share you guys my engine unless one of you guys pay me a lot of
> money. But I can teach you guys how to set this up step-by-step so you guys don't spend any
> usage and make the maximum amount of money from your project as possible. If you guys want
> to learn how to do that, follow me on Instagram and TikTok @oogwaybusiness. I'll teach
> everything there for free.

### Мои бележки (не са от видеото)

- **Най-ценното тук е съветът за „двигателя".** Claude да напише скриптове веднъж, вместо да
  върши една и съща работа всеки път. Това наистина пести лимит и важи за всеки
  повтарящ се процес.
- Цифрите не съвпадат напълно. На екрана е „Est. rewards" ($4,934), което прилича на
  възнаграждение за гледания, а не на комисиона от продажби в TikTok Shop. Не са проверени.
- AI снимки на хора с продукт трябва да се **отбелязват като AI съдържание** в TikTok.
  Подвеждащо представяне на продукт може да наруши правилата на TikTok Shop.

---

## 8. YouTube Kids + AI „= $10,000/месец" (Claude + Higgsfield)

- **Линк:** https://www.instagram.com/reel/DgbrTm6hvfk/
- **Записано на:** 2026-12-10
- **Език:** английски
- **Дължина:** ~48 сек
- **Формат:** авторът играе „пещерен човек" и говори на единични думи
- **Текст на екрана:** `YouTube Kids + Ai = $10,000/month 💸💸 (explained by a caveman)`

### Стъпките

1. В Claude: **Customize → Connectors → Add custom connector**
   (във видеото: Plugins → Connectors).
   - Name: `Higgsfield`
   - MCP server URL: `https://higgsfield.ai/mcp`
   - Натискаш Continue и следваш стъпките.
2. Отиваш в YouTube и намираш популярен детски канал. Във видеото: *NuNu TV Nursery Rhymes*.
3. Правиш скрийншот на thumbnail на успешно видео.
4. Връщаш се в Claude, поставяш скрийншота и промпта:
   ```text
   Use Higgsfield to turn this thumbnail into a short, high-energy animated video in the
   same colorful style. Keep the characters, colors, and scene consistent with the
   original image. Add simple, smooth motion (bouncing, blinking, moving objects) that
   feels natural for a kids' YouTube Short. Bright, fun, loopable, no watermarks or text
   from the original channel.
   ```
5. Higgsfield прави анимацията. Във видеото: 3D момиченце с жълт гащеризон танцува сред
   балончета и пеперуди.
6. Публикуваш като YouTube Short. „Print money. Easy. Even caveman can do it."

### Транскрипт (оригинал)

> Claude. Go to Claude. Plugins, click plugins. Go to connectors, add custom connector.
> Name: Higgsfield. Paste link. Follow steps. New tab. Open new tab. YouTube. Go YouTube,
> find popular kids channel. Screenshot. Screenshot. Go back: Claude. Paste screenshot.
> Paste prompt. Higgsfield make kids YouTube Short. You post YouTube Short, print money.
> Easy. Even caveman can do it.

### Мои бележки (не са от видеото)

- ⚠️ **Методът копира чуждо съдържание.** Промптът казва изрично да се запазят персонажите и
  сцената от thumbnail-а на друг канал и да се махне неговият текст и воден знак. Това е
  копиране на чужди персонажи и може да доведе до сваляне на видеата за авторски права и
  наказания за канала. Ако ползваш идеята, прави **свои персонажи** и ползвай чуждите
  thumbnails само за вдъхновение за стил и теми.
- **Детското съдържание носи по-малко пари, отколкото звучи.** Видеата, маркирани като
  „made for kids", нямат персонализирани реклами и коментари, затова приходът на гледане
  обикновено е по-нисък. YouTube също така ограничава масовото, нискокачествено AI
  съдържание. Сумата от $10,000/месец е само заглавие — във видеото няма никакво
  доказателство.
- Твоят сегашен Higgsfield connector в Claude е **само за четене** и не може да генерира.
  За генериране трябва пълният Higgsfield connector: https://higgsfield.ai/mcp?tab=claude

---

## 9. Craft Anything — „най-опасният плъгин за Claude Code"

- **Линк:** https://www.instagram.com/reel/DguiQw8MRdj/
- **Записано на:** 2026-12-10
- **Език:** български
- **Дължина:** ~26 сек
- **Автор:** @stiliyanbiz
- **Тема:** плъгин за Claude Code, който пресъздава сайт, игра или приложение по линк

### Какво прави (според видеото)

1. Даваш му **линк** към сайт, игра или приложение и избираш тип: A website / A game / An app.
2. Той го **построява наново** с Claude Code.
3. **Проверява се сам:** снима резултата, сравнява го пиксел по пиксел с оригинала и дава
   оценка за прилика (на екрана: 71% → 73% → 83% → **93%**). Поправя кода и повтаря, докато
   двете не станат еднакви.
4. Етапи на екрана: Study → Build → Check → Ready.
5. **Безплатен, с отворен код (GitHub).** На екрана: `craft-anything`, „РАННА АЛФА",
   ★ 50.6k, дата 09.12.2026.
6. CTA: коментар **„CRAFT"** за линка. Линкът не е показан във видеото.

### Транскрипт (оригинал)

> Това е най-опасният плъгин за Claude Code в момента. Плъгинът се казва Craft Anything.
> Даваш му линк към сайт, игра или приложение, и той го построява наново. Но силата не е в
> това. Силата е, че проверява сам себе си. Снима резултата, сравнява го пиксел по пиксел с
> оригинала, оценява се и започва пак. И така, докато двете не станат еднакви. Безплатен е
> и е с отворен код. И не, не копираш сайта, а разбираш как е построен. Коментирай „CRAFT"
> и ще ти пратя линка.

### Мои бележки (не са от видеото)

- **Полезното тук е подходът, не самият плъгин.** Claude прави нещо, снима го, сравнява го с
  целта и повтаря. Такъв цикъл работи добре за всякакъв дизайн по образец, например по твой
  макет или скрийншот. Мога да го направя и без плъгина: Claude Code + браузър + скрийншоти.
- **„Не копираш сайта" е само на думи** — инструментът буквално прави копие. За учене е
  добре. Не публикувай копие на чужд сайт или игра: дизайнът, текстовете, картинките и
  марката са защитени от авторско право и запазени марки.
- **Не съм търсил и проверявал репото.** 50.6k звезди за „ранна алфа" с дата от вчера е
  подозрително много. Преди да инсталираш плъгин от непознат линк, прегледай кода —
  плъгините за Claude Code могат да изпълняват команди на компютъра ти.

---

## 10. Amazon KDP — AI книжки за оцветяване („$140,000 от една книга")

- **Линк:** https://www.instagram.com/reel/Dgvg2uIBuOU/
- **Записано на:** 2026-12-10
- **Език:** английски
- **Дължина:** ~55 сек
- **Hook (текст на екрана):** `How to be a millionaire in 2027 cheat code` /
  `potentially make 140,000 USD/month`. На глас: „Ще изтрия видеото след 12 часа".

### Стъпките (както са във видеото)

1. **Проучване в Amazon:** гледаш най-продаваните книжки за оцветяване. Пример: *Cozy Friends*
   от Coco Wyo — $12, 4.7★ (12,540 отзива). Авторът смята $12 × 12,000 = $144,000.
2. Правиш **скрийншот** на страницата като образец.
3. Отиваш на **teamily.ai** („безплатния генератор, който ползвам"), даваш скрийншота и промпта:
   ```text
   Create a premium 15 page colouring book 8.5x11 inches with chibi style cute baby
   animals making food, shopping, reading books, eating healthy food, riding bikes, on the
   playground etc. Make sure that the designs are not too complex and suitable for
   children 3-8. Also make sure there is a black border on every page, exactly the same
   width and location. Also make a cover page that is suitable for the colouring book.
   ```
4. Изчистваш изображенията в **Canva** и експортираш като **PDF Print**.
5. Качваш в **Amazon KDP** като paperback. Amazon печата и доставя.
6. Рекламираш безплатно в **Pinterest**.
7. CTA: коментар „coloring book" за целия процес.

### Твърденията на автора

- На 22 години е, изкарва „$120" от вкъщи (вероятно на час) и преди е чистил тоалетни в
  McDonald's. На телефона показва баланс $18,812.83.
- „Не е Amazon FBA, не е дропшипинг, не продавам курс."

### Транскрипт (оригинал)

> I'm gonna delete this video in 12 hours because you guys do what I say, you're gonna make a
> lot of money. I'm literally 22 years old, I make $120 strictly from home, and I used to
> clean toilets at McDonald's. And this is not Amazon FBA, this is not dropshipping, I'm not
> trying to sell you some course. I literally just want to show you what I do for free.
>
> So I'm gonna put you onto the best and easiest side hustle in 2027, and it's called KDP
> Automation. Now first, you're gonna go to Amazon and look at the coloring books. This one
> is selling for $12 and it's sold over 12,000 copies. If you do the math, that's over
> $140,000 off one single book.
>
> Screenshot the page as a reference, then go to teamily.ai. It's the free generator I use,
> and put in the screenshot and this exact prompt: let it cook, and you'll get some images
> just like these.
>
> Now clean it up on Canva and export the whole thing as a PDF file, and upload it to Amazon
> KDP as a paperback. It handles all the printing and shipping for you. Now make sure you
> market the crap out of it on Pinterest free. If you're still struggling, just comment
> 'coloring book' and I'll send you my exact workflow.

### Мои бележки (не са от видеото)

- **Сметката е грешна.** 12,540 са **отзиви**, не продажби. Освен това $12 е цената на
  корицата, а не печалбата. При KDP авторът получава около 60% от цената минус разхода за
  печат — за книжка за оцветяване това са няколко долара на брой. И „$140,000 от една книга"
  не е „$140,000 на месец", както пише на екрана.
- Amazon изисква да **декларираш AI съдържание** при качване в KDP. Пазарът на книжки за
  оцветяване е пренаситен с AI книжки, затова за продажби трябва нещо отличаващо се.
- Не копирай персонажите или стила на конкретна успешна книга (Coco Wyo е известна марка).
  Използвай я само като ориентир за формат и тема.
- „Ще изтрия видеото след 12 часа" е стандартен трик за спешност. teamily.ai не е проверен.
