# 🟩 Minecraft Parkour Background — Production Guide

## Overview

Minecraft parkour footage is the visual backbone of your Reddit story videos.
It gives viewers something to watch while listening, dramatically increasing retention vs. a static screen.

---

## 🎮 Option 1: Record Your Own (Best Quality)

### What You Need
- **Minecraft Java Edition** (has the best parkour maps)
- **OBS Studio** (free screen recorder) — [obsproject.com](https://obsproject.com)
- **A parkour map** (see list below)

### Recording Setup in OBS
```
Video → Base Resolution: 1920×1080
Video → Output Resolution: 1920×1080 (for YouTube) OR 1080×1920 if your monitor rotates
FPS: 60
Encoder: NVENC (Nvidia GPU) or x264 (CPU)
Bitrate: 6000 kbps
```

> 💡 **Record in 16:9, then crop to 9:16 in editing** (CapCut does this automatically)

### Minecraft Settings for Clean Footage
- **FOV:** 90–100 (wider = more cinematic)
- **Render Distance:** 12–16 chunks
- **Graphics:** Fancy (or use shaders for beautiful visuals)
- **Recommended shaders:** [BSL Shaders](https://bitslablab.com/) (free) — makes it look incredible
- **Resource pack:** Default or a clean/minimal pack (no cartoon textures)
- **Remove HUD:** Press F1 to hide hotbar/health — looks cleaner on video
- **Smooth camera:** Enable "Smooth Camera" in Options → Mouse Settings

### Best Free Parkour Maps
| Map | Where to Download |
|-----|------------------|
| Parkour Paradise | [MinecraftMaps.com](https://www.minecraftmaps.com/parkour-maps) |
| The Floor Is Lava | MinecraftMaps.com |
| Sky High (custom) | PlanetMinecraft.com |
| Hypixel Parkour | Log into Hypixel server (free) |
| Mineplex Parkour | Log into Mineplex server (free) |

### Recording Tips
- Record 30–60 minute sessions to build a footage library
- Play the SAME sections on loop for long-form videos
- Fail on purpose occasionally — it makes the footage look more natural
- DON'T show the player name tag (remove it in settings or blur in editing)

---

## 🎬 Option 2: Use Free-to-Use Footage

Search YouTube for:
- `"minecraft parkour footage no copyright"`
- `"minecraft parkour free to use 1 hour"`
- `"minecraft background gameplay free"`

**Check the video description** to confirm it's actually free to use (many creators provide footage packs for other creators).

**Recommended channels** that provide free footage:
- Search "Minecraft parkour background footage" — new channels post these regularly for other content creators to use

---

## 🖥️ Option 3: AI-Generated / Automated Minecraft

Some tools allow you to generate or source Minecraft clips programmatically. This is more advanced — see `automation/` folder for future scripts.

---

## 🎞️ Editing the Parkour Into Your Video

### In CapCut (Mobile — Easiest)
1. Import narration audio first
2. Add Minecraft parkour clip as background video
3. Use "Auto Caption" to add subtitles from the audio
4. Adjust subtitle style: Font = Bold, Color = White, Background = subtle dark
5. Add your channel watermark (small logo, bottom right)
6. Export at 1080×1920 (vertical)

### In DaVinci Resolve (Desktop — Best Quality)
1. Create new project: 1080×1920, 30fps
2. Import narration MP3 to timeline
3. Import parkour footage above it
4. Crop/scale parkour to fill 9:16 frame
5. Add blur background if needed to fill frame
6. Sync subtitles using Subtitle track
7. Add text overlays for key moments
8. Color grade: slightly desaturate, add slight vignette for cinematic look
9. Export: H.264, 1080×1920, 30fps, 10Mbps bitrate

---

## 🎨 Visual Enhancers

### Shaders That Make Minecraft Look Cinematic
| Shader | Performance | Visual Quality |
|--------|-------------|----------------|
| BSL Shaders | Medium | ⭐⭐⭐⭐⭐ |
| Complementary Shaders | Medium-High | ⭐⭐⭐⭐⭐ |
| Sildur's Vibrant Shaders | Low-Medium | ⭐⭐⭐⭐ |
| Chocapic Shaders | Low | ⭐⭐⭐ |

### Color Grading Presets (Apply in DaVinci Resolve)
- **Moody/Dark:** Lower highlights, boost shadows slightly, slight teal + orange look
- **Vibrant:** Boost saturation +15, contrast +10
- **Cinematic:** Add slight vignette, film grain at 0.5, desaturate 5%

---

## 📦 Building Your Footage Library

**Goal:** Have 10+ hours of recorded Minecraft parkour footage you can cycle through.

Recording schedule suggestion:
- **Week 1:** Record 2 hours of parkour on Map A
- **Week 2:** Record 2 hours on Map B with different shaders
- **Week 3:** Record nighttime gameplay, shader variants
- **Ongoing:** Whenever you have spare time, record 30–60 min sessions

With 10 hours of footage, you can produce months of content without re-recording.

---

## ✅ Parkour Footage Checklist

- [ ] Minecraft installed
- [ ] OBS configured (see settings above)
- [ ] Shaders installed (BSL recommended)
- [ ] Parkour map downloaded and loaded
- [ ] HUD hidden (F1)
- [ ] Player name tag removed/hidden
- [ ] At least 2 hours of footage recorded for first month
