# 🎬 Rainbow Buds — Full AI Production Guide

How to take a completed episode folder (SCRIPT.md + SONG.md + AI_PROMPTS.md)
and turn it into a finished video using 100% AI tools.

---

## 🛠️ Your Complete Free AI Stack

| Step | Tool | Price | What It Does |
|------|------|-------|-------------|
| 1. Characters/Scenes | Midjourney or DALL-E 3 | Free/$10/mo | Generates all artwork |
| 2. Animation | Pika Labs or Kling AI | Free tier | Animates still images |
| 3. Voice | ElevenLabs | Free (10k chars) | AI character voices |
| 4. Music/Songs | Suno AI | Free (50 songs/day) | Generates the episode song |
| 5. Editing | CapCut | Free | Assembles everything |
| 6. Captions | CapCut Auto-Caption | Free | Adds subtitles |
| 7. Thumbnails | Canva | Free | Creates the YouTube thumbnail |

**Total cost to start: $0/month**

---

## 📋 Step-by-Step Production Workflow

### STEP 1: Generate Character Art (Day 1 — 1–2 hours)

Open your episode's `AI_PROMPTS.md` and go to the IMAGE PROMPTS section.

**Using DALL-E 3 (in ChatGPT):**
1. Go to ChatGPT (GPT-4 with image generation)
2. Paste the image prompt exactly as written
3. Generate 4 variations, pick the best
4. Save as PNG at highest quality

**Using Midjourney:**
1. Type `/imagine` in Discord
2. Paste the prompt
3. Add `--ar 16:9` for landscape or `--ar 9:16` for vertical
4. Add `--style cute` for soft Cocomelon-like results
5. Upscale your favorite

**Tips:**
- Generate character reference sheets FIRST (all angles of each character)
- Save reference images — use them in every future prompt with "consistent with [ref]"
- Aim for 6–8 scene images per episode

---

### STEP 2: Animate the Images (Day 1 — 1–2 hours)

**Using Pika Labs (pika.art):**
1. Upload your generated image
2. Type the animation prompt from `AI_PROMPTS.md`
3. Set duration: 3–5 seconds
4. Motion strength: 2–3 (subtle movement is more professional)
5. Download as MP4

**Using Kling AI (klingai.com):**
1. Upload image → "Image to Video"
2. Paste animation prompt
3. Duration: 5 seconds
4. Download MP4

**What to animate:**
- Opening scene (characters moving/walking)
- The emotional beat moment (character's reaction)
- The song sequence (characters dancing/singing)
- Closing shot (wave goodbye)
- Everything else can be still images with subtle zoom (Ken Burns effect)

---

### STEP 3: Generate the Song (Day 1 — 30 min)

**Using Suno AI (suno.com):**
1. Go to Create → Custom mode
2. Paste the full lyrics from `SONG.md`
3. In the "Style" box, paste the Suno prompt from `SONG.md`
4. Generate 2 versions, pick the best
5. Download as MP3

**Tips:**
- Generate twice — results vary significantly
- If the AI changes the lyrics, regenerate
- Download both the full song AND the instrumentals (useful for the bridge/quiet sections)

---

### STEP 4: Record the Voices (Day 1 — 1 hour)

**Using ElevenLabs (elevenlabs.io):**
1. Open `AI_PROMPTS.md` → VOICE PROMPTS section
2. For each character, create a new voice preset with the settings listed
3. Open `SCRIPT.md`, copy one character's lines
4. Paste into ElevenLabs speech synthesis
5. Generate → Download MP3
6. Repeat for every character

**Organization tip:**
Name your files: `ep01_pip_scene1.mp3`, `ep01_rosie_scene2.mp3`, etc.

**ElevenLabs free tier:** ~10,000 characters/month
- Average episode has ~500–800 words of dialogue
- Free tier = roughly 12–20 episodes per month ✅

---

### STEP 5: Assemble in CapCut (Day 2 — 2–4 hours)

**Project Setup:**
1. Open CapCut Desktop
2. New project → Ratio: 16:9 (1920×1080) for YouTube, or 9:16 for Shorts/TikTok
3. FPS: 30

**Import everything:**
- All animated video clips (.mp4)
- All still scene images (.png)
- All voice audio files (.mp3)
- The episode song (.mp3)
- Background music (soft ambient — from YouTube Audio Library)

**Timeline assembly:**

```
[VIDEO TRACK 1]  Scene 1 clip | Scene 2 clip | Scene 3 clip | Song sequence | Resolution | Ending
[VIDEO TRACK 2]  Character cutouts for dialogue scenes (optional)
[AUDIO TRACK 1]  Dialogue (voice files, synced to scene)
[AUDIO TRACK 2]  Song (plays during song sequence)
[AUDIO TRACK 3]  Background ambient music (very quiet, -20dB, runs whole episode)
[AUDIO TRACK 4]  Sound effects (giggles, sparkles, etc.)
[TEXT TRACK]     Auto-captions + text overlays for key words
```

**Ken Burns Effect (for still images):**
- Select still image → Animation → "Ken Burns"
- Slow subtle zoom — makes it feel alive without expensive animation

**Auto-Captions:**
1. Select your voice audio track
2. Text → Auto Captions
3. Style: Bold, white text, dark outline
4. Font: Fredoka One (upload from Google Fonts)
5. Position: Lower third

---

### STEP 6: Export Settings

**For YouTube (Long-form, 16:9):**
```
Resolution: 1920×1080
Frame rate: 30fps
Format: MP4
Quality: High (recommended)
Bitrate: 10–15 Mbps
```

**For TikTok / Reels / YouTube Shorts (9:16):**
```
Resolution: 1080×1920
Frame rate: 30fps
Format: MP4
Quality: High
Bitrate: 8–10 Mbps
```

> 💡 Export BOTH versions from one project — just change the canvas ratio.
> CapCut lets you auto-reframe 16:9 content to 9:16 with smart crop.

---

### STEP 7: Create Thumbnail (30 min)

**Using Canva:**
1. New design → YouTube Thumbnail (1280×720)
2. Background: Solid bright color matching episode's character
3. Import your best character image (use the one with the most expressive face)
4. Big bold text: Episode title, max 4 words
5. Font: Fredoka One, white with purple/dark outline
6. Add a small "Ep. 1" badge in corner
7. Download as PNG

---

## ⏱️ Production Time Per Episode

| Task | Time |
|------|------|
| Generate images | 1–2 hours |
| Animate clips | 1–2 hours |
| Generate song | 30 min |
| Record voices | 1 hour |
| Assemble in CapCut | 2–4 hours |
| Thumbnail | 30 min |
| **Total** | **~6–10 hours per episode** |

With practice, this drops to **4–6 hours per episode**.

Batch production tip: Generate ALL images and animations for 4 episodes in one day, then edit them over the following days.

---

## 📅 Recommended Production Schedule

| Day | Task |
|-----|------|
| Monday | Generate all images + animations for this week's episode |
| Tuesday | Generate voices + song |
| Wednesday | Assemble in CapCut |
| Thursday | Export + create thumbnail + write caption |
| Friday | Upload to YouTube + TikTok + Instagram |
| Weekend | Plan next week's episode using `episode_planner.py` |

---

## 🌟 Quality Checklist Before Posting

- [ ] Episode runs 2–4 minutes (long-form) or 60s (short clip)
- [ ] All dialogue is clear and audible
- [ ] Song is the highlight — it should be catchy
- [ ] Auto-captions are on and correct
- [ ] Thumbnail is bright and faces are visible
- [ ] Title is set to "Made for Kids" on YouTube
- [ ] Description is filled out
- [ ] Tags include: cocomelon, kids songs, rainbow buds, nursery rhymes, toddler videos
- [ ] Cross-posted to TikTok and Instagram as Reels

---

## 🔗 Useful Links

- [ElevenLabs](https://elevenlabs.io) — AI voices
- [Suno AI](https://suno.com) — AI music generation
- [Pika Labs](https://pika.art) — image to video animation
- [Kling AI](https://klingai.com) — alternative animation tool
- [CapCut Desktop](https://www.capcut.com) — video editing
- [Canva](https://canva.com) — thumbnails and graphics
- [YouTube Audio Library](https://studio.youtube.com/channel/UC/music) — free background music
- [Pixabay Sound Effects](https://pixabay.com/sound-effects/) — free SFX
