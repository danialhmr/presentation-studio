[![Presentation Studio — a Codex skill for Persian slides, storytelling and PowerPoint motion](docs/cover.jpg)](https://danialhmr.github.io/presentation-studio/)

<p align="center">
  <a href="https://danialhmr.github.io/presentation-studio/"><b>Interactive showcase</b></a> ·
  <a href="https://github.com/danialhmr/presentation-studio/raw/main/docs/presentation-studio.zip">Download skill</a> ·
  <a href="https://github.com/danialhmr/presentation-studio/raw/main/docs/Luna.pptx">Get LUNA.pptx</a> ·
  <a href="#requirements">Requirements</a>
</p>

# Presentation Studio

<div dir="rtl">

**استودیوی ارائه** یک مهارت برای کدکس است که ۱۶ تخصص را از طراحی روایت تا بازبینی پاورپوینت در یک مسیر کاری جمع می‌کند. می‌توانی از یک فایل منبع شروع کنی، فقط چیدمان فارسی را اصلاح کنی یا برای نمایش یک مفهوم علمی، حرکت مرحله‌ای طراحی کنی.

در [نمایشگاه تعاملی](https://danialhmr.github.io/presentation-studio/) لغزنده را جابه‌جا کن و تغییر بخش روشن ماه را ببین. نمونهٔ «لونا» پنج اسلاید فارسی با دو گذار مورف، یک انیمیشن درون اسلاید و یک پاسخ مرحله‌ای دارد.

</div>

A Codex skill that connects source material, visual design and presentation review. It brings together 16 disciplines in one entry point. Request a complete presentation or ask for a single change, such as fixing mixed Persian and English labels while preserving chart directions.

## LUNA · From question to demonstration

[![The four principal phases shown in the Persian lesson](docs/slide-4.jpg)](https://danialhmr.github.io/presentation-studio/#luna)

| Ask a question | Follow the light | Pause for an answer |
|---|---|---|
| ![Opening question](docs/slide-1.jpg) | ![Light direction](docs/slide-2.jpg) | ![Closing slide](docs/slide-5.jpg) |

Try the [five-slide lesson](https://github.com/danialhmr/presentation-studio/raw/main/docs/Luna.pptx) in PowerPoint Slide Show. On the last slide, let the Moon cycle before clicking to reveal the explanation. The static gallery shows the final answer.

The Moon illustrations are original procedural drawings. The texture, orientation and time scale are illustrative. The scientific reference is [NASA Science · Moon Phases](https://science.nasa.gov/moon/moon-phases/).

## Install · نصب

<div dir="rtl">
فایل فشردهٔ مهارت را از پیوند بالای صفحه دریافت کن. پوشهٔ داخل آن را در مسیر مهارت‌های کدکس قرار بده، کدکس را دوباره باز کن و درخواستت را همراه فایل منبع بفرست.
</div>

1. Download the [skill ZIP](https://github.com/danialhmr/presentation-studio/raw/main/docs/presentation-studio.zip) and extract it.
2. Place the single `presentation-studio` folder under `~/.codex/skills/`. On Windows the resulting path is `%USERPROFILE%\.codex\skills\presentation-studio\SKILL.md`. Back up any existing copy before replacing it.
3. Restart Codex and invoke the skill with a source file or brief.

```text
$presentation-studio از فایل پیوست یک ارائهٔ فارسی پنج‌اسلایدی با یادداشت سخنران بساز. روی اسلاید آخر پاسخ را با کلیک نشان بده.
```

```text
$presentation-studio Review this deck for RTL issues and overlapping labels. Report the slide number and proposed fix for each issue.
```

## Inside the studio

| Area | Capabilities |
| --- | --- |
| Narrative | Workflow coordination, storytelling, slide design |
| Art direction | Visual direction, backgrounds, palette, template analysis, composition |
| Evidence | Infographics, data visualization, financial charts |
| Persian | Right-to-left layout, typography |
| Motion | Native PowerPoint Morph and cue planning, animated mechanisms |
| Review | Slide quality checks and export inspection |

Browse the [skill entry point](presentation-studio/SKILL.md), [specialist guides](presentation-studio/references/) and [helper scripts](presentation-studio/scripts/).

## Requirements

- Use the skill in Codex. Available creation and rendering tools determine the output formats.
- Python 3 runs contrast, geometry and storyboard checks. The optional GIF helper also uses Pillow.
- Native motion automation uses Windows, PowerShell and desktop PowerPoint. Use a Morph-compatible PowerPoint version for playback.
- Choose an installed font with Persian glyphs. The example uses Tahoma for Persian and Arial for Latin text. Fonts are not bundled.

The [interactive page](https://danialhmr.github.io/presentation-studio/) is served from `docs/`. For a local preview, run `python -m http.server 8000 --bind 127.0.0.1 --directory docs` in the repository and open [localhost](http://127.0.0.1:8000/).

