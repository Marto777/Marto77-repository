# Как да продължиш на компютъра

## 1. Къде е всичко

**Кодът и информацията са в GitHub.** Repo-то е `Marto777/Marto77-repository`, клонът е `claude/blissful-cannon-izv262`, а проектът е в папка `tuff-edits/`.

| Папка или файл | Какво има |
|---|---|
| `CLAUDE.md` (в корена) | Бележки за Claude Code: кой си, какво правим, правилата, следващите стъпки. Claude Code го чете сам. |
| `tuff-edits/HANDOFF.md` | Този файл. |
| `tuff-edits/tuff_edit.py` | Програмата, която прави едитите. |
| `tuff-edits/recipes/` | Рецептите на едитите (01, 02, 03) и транскриптите (`words/`). |
| `tuff-edits/music/` | Нашата музика: phonk_a, phonk_b, requiem. |
| `tuff-edits/branding/` | Профилна снимка, банер, воден знак и `channel_info.md` (описание, ключови думи, стъпки). |
| `tuff-edits/tools/sources.tsv` | Откъде е взет всеки клип: YouTube видео и секунди. |
| `tuff-edits/tools/` | Скриптове: сваляне на клипове, отделяне на гласа, надписи, картинки за канала. |

**Видеата не са в GitHub (твърде големи са). Пратих ти ги в чата за сваляне:**

| Файл | Какво е |
|---|---|
| `01_spoke_army.mp4` | Едит #1 |
| `02_the_mafia.mp4` | Едит #2 |
| `03_tomb_story_tiktok.mp4` | Едит #3, версията за качване (62 MB) |
| `SMP-Cinema_raw_clips_1.zip`, `_2.zip` | Суровите клипове и отделените гласове. Трябват само ако искаш пак да рендерираш. Може и да не ги сваляш, защото скриптът ги сваля наново безплатно (виж т. 3). |

## 2. Препоръчителна папка на компютъра: `C:\SMP-Cinema`

1. Инсталирай:
   - **Git**: https://git-scm.com;
   - **Python 3.11+**: https://python.org, с отметка "Add to PATH";
   - **ffmpeg**: в PowerShell `winget install Gyan.FFmpeg`;
   - **Claude Code**: https://code.claude.com.
2. В PowerShell:
   ```
   git clone -b claude/blissful-cannon-izv262 https://github.com/Marto777/Marto77-repository C:\SMP-Cinema
   cd C:\SMP-Cinema\tuff-edits
   pip install numpy opencv-python pillow yt-dlp demucs soundfile
   mkdir work\music, out
   copy music\*.mp3 work\music\
   ```
3. Видеата:
   - Сложи свалените готови `.mp4` в `C:\SMP-Cinema\tuff-edits\out\`.
   - За суровите клипове има два начина:
     - разархивирай zip файловете в `C:\SMP-Cinema\tuff-edits\work\`, така че да се получат `work\clips\` и `work\vocals\`;
     - или ги свали наново безплатно с `python tools\fetch_sources.py`.

## 3. Как да пренесеш самия чат

Claude Code може да изтегли облачна сесия на компютъра заедно с разговора.

1. В `C:\SMP-Cinema` пусни `claude`.
2. Влез със същия claude.ai акаунт (`claude auth login`).
3. Напиши `/teleport` и избери тази сесия. Или в claude.ai/code отвори менюто на сесията → **Open in** → **Terminal**, копирай командата и я пусни в `C:\SMP-Cinema`.

Изисквания:
- папката трябва да е clone на същото repo;
- git трябва да е чист: без незапазени промени;
- клонът трябва да е качен (вече е).

Разговорът се пренася, но старите части са само като обобщение. Затова `CLAUDE.md` и този файл съдържат всичко важно.

Документация: https://code.claude.com/docs/en/claude-code-on-the-web (раздел "Pull a cloud session into your terminal").

## 4. Полезни команди (в `C:\SMP-Cinema\tuff-edits\recipes`)

```
python 03_build.py                                  # обновява рецептата на едит #3
python ..\tuff_edit.py 03_tomb_story.json --preview # бърза проба
python ..\tuff_edit.py 03_tomb_story.json           # пълен рендер -> out\
python ..\tools\brand.py ..\branding                # картинките на канала наново
```

## 5. Какво следва

1. Създай канала: SMP Cinema, `@smpcinema`, с `smpcinema441@gmail.com`. Стъпките са в `branding/channel_info.md`.
2. Свържи го с vidIQ.
3. Около 10 клипа от https://www.youtube.com/watch?v=FZcTjE_PdBU. Първо кажи колко кредита ще струват.
