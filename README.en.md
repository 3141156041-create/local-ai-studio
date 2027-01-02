# Local AI Studio

An AI toolbox that runs on your local large model: **video editing,
video generation, AI comic drama, and mainstream AI features** — fully
on-device. It auto-detects your hardware and installed models, marks
every tool Ready / Model needed / Engine needed / Too heavy, and
recommends models that fit your computer.

## Download

Grab the installer from
[Releases](https://github.com/3141156041-create/local-ai-studio/releases)
and double-click — clean minimal window, no Python needed.
From source: `start-windows.bat` / `start-mac.command` / `./start-linux.sh`.

## Features (62 capabilities · 46 entries)

- **v0.6.0 office/life/research/frontier + phone PWA**: 23 new
  capabilities (invoices, contracts, meetings, resumes, service
  scripts, topics, reading notes, bookkeeping, novel continuation,
  murder mystery, debate, mistakes, vocabulary, plus honestly
  labelled assistants for patents, papers, experiments, 3D,
  robotics, chips, quantum, BCI, autonomous driving, materials).
  Writing/Learning/Tech merge into group entries (62 capabilities,
  46 visible entries). Phone PWA: run `local-ai-studio serve` on
  the home computer, open its LAN address on the phone and
  "Add to Home Screen"; tools run on the home computer.
- **v0.5.0 simple & fast**: whole-card click, ready tools first,
  All / Ready-only / Recent filters, Ctrl+K search, Ctrl+Enter to run,
  Esc to go back, loading skeletons, toast hints; lighter editor dragging
  and painter layer rendering, parallel cached engine detection, and a
  collapsing sidebar in narrow windows. Clean minimal UI throughout:
  white background, light-grey sidebar, thin dividers, capsule buttons,
  no gradients, frosted glass or glow

Create (chat, writing, comic drama, scripts, translation, code),
Video (text-to-video via ComfyUI, trim, merge, compress, vertical 9:16,
GIF, subtitles, highlights), Image (pro painter with layers/brushes/AI generation/retouch, text-to-image, background removal,
upscale), Audio (speech-to-text, TTS, denoise), Productivity
(document Q&A, meeting notes, OCR, vision), plus the Trust trio
(v0.4.0): Answer Check (citations, number provenance, absolute-claim
flags, optional local-model review), AI Content Label (caption,
watermark text, provenance record with content fingerprint), and
Fit Check (can this tool/model run on my PC, is it worth the budget,
with better-fitting alternatives). All three are built-in and work
without a model.

Honest note: image/video generation needs a local engine such as
ComfyUI plus its models; the studio detects it, recommends fitting
models and writes prompts. Editing runs for real via ffmpeg; LLM tools
run via local Ollama.

## Memory & Evolution — smarter the more you use it

Memory of your preferences, feedback learning with distilled rules,
prompt optimization from your best samples, a local knowledge base
(RAG), and visible evolution levels. All data stays in
`~/.local-ai-studio/`, exportable/importable.

10 languages: Chinese, English, Japanese, Korean, Spanish, French,
German, Portuguese, Russian, Arabic (RTL).

Sponsor: https://afdian.com/a/musediary

## Pro Editor × AI (v0.2.0)

Multi-track timeline (picture-in-picture / main / text / music / voice),
27 transitions, color grades, SRT subtitles, audio mixing with loudness
mastering, aspect/fps/codec export presets with progress. AI linkage:
auto rough-cut (silence + scene detection), AI subtitles (script or
Whisper), AI voice-over (offline system TTS), and one-click AI comic
drama (story -> storyboard -> vertical film with subtitles and narration).

## Pro Painter × AI Generation (v0.3.0)

Layers (blend modes, opacity, lock, merge, project save/load), 18 tools
(brush/pencil/marker/watercolor/airbrush/eraser/clone/smudge/fill/text/
selection, pressure support, undo/redo), AI text-to-image / image-to-image /
inpainting with painted mask and 10 style presets via local ComfyUI or SD
WebUI (results land on a new layer), and retouch filters (adjust, auto
enhance, blur, sharpen, sepia, posterize, vignette, denoise, sketch...).
Export PNG/JPG/WebP. A 4-layer demo painting loads in one click.
