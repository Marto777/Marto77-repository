# Запазени видеа от Instagram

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
