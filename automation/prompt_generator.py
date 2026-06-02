#!/usr/bin/env python3
"""
Rainbow Buds — AI Prompt Generator
=====================================
Given an episode theme and lesson, auto-generates all the AI prompts
needed to produce the episode: image prompts, animation prompts,
voice settings, music prompts, and captions.

Usage:
    python prompt_generator.py
    python prompt_generator.py --episode 11 --theme "Pip learns to tie shoelaces" --lesson "patience"
"""

import argparse
from dataclasses import dataclass

# ─── CHARACTER DEFINITIONS ────────────────────────────────────────────────────

CHARACTERS = {
    "pip": {
        "color": "sunshine yellow",
        "design": "round chubby face, big curious eyes, yellow skin tone, two tufts of yellow hair, yellow t-shirt and overalls",
        "voice_model": "Aria",
        "voice_pitch": "+15%",
        "voice_stability": 0.40,
        "voice_clarity": 0.80,
        "voice_style": 0.60,
        "voice_notes": "Sounds like excited 4-year-old. Fast speech, very expressive, goes up at end of sentences.",
    },
    "rosie": {
        "color": "soft pink",
        "design": "round face with flower-petal hair, rosy cheeks, tiny button nose, pink dress with flower pattern",
        "voice_model": "Charlotte",
        "voice_pitch": "natural",
        "voice_stability": 0.65,
        "voice_clarity": 0.75,
        "voice_style": 0.35,
        "voice_notes": "Soft, gentle, slightly breathy. Never loud.",
    },
    "blaze": {
        "color": "bright orange",
        "design": "spiky orange hair, wide grin, always slightly in motion, orange hoodie, lightning bolt sneakers",
        "voice_model": "Adam",
        "voice_pitch": "+20%",
        "voice_stability": 0.25,
        "voice_clarity": 0.85,
        "voice_style": 0.80,
        "voice_notes": "LOUD, fast, high energy. Barely controlled excitement.",
    },
    "dewey": {
        "color": "sky blue",
        "design": "round face with big dreamy eyes, small headphones around neck, blue striped shirt",
        "voice_model": "Rachel",
        "voice_pitch": "natural",
        "voice_stability": 0.55,
        "voice_clarity": 0.78,
        "voice_style": 0.45,
        "voice_notes": "Calm, melodic, sometimes hums before speaking.",
    },
    "mama": {
        "color": "warm green",
        "design": "tall, curly green-tinted hair, big warm smile, apron, kind eyes",
        "voice_model": "Dorothy",
        "voice_pitch": "natural",
        "voice_stability": 0.75,
        "voice_clarity": 0.70,
        "voice_style": 0.20,
        "voice_notes": "Warm, calm, loving. Slow deliberate pace. Never rushed.",
    },
    "papa": {
        "color": "soft purple",
        "design": "round face, big purple curly beard, laugh lines, cozy sweater",
        "voice_model": "Arnold",
        "voice_pitch": "natural",
        "voice_stability": 0.50,
        "voice_clarity": 0.75,
        "voice_style": 0.65,
        "voice_notes": "Deep, warm, playful. Does silly voices. Big laugh.",
    },
}

STYLE_BASE = "3D Pixar/Cocomelon animation style, soft rounded shapes, no sharp edges, warm golden lighting, bright saturated colors, child-friendly, age 2-6 appropriate"


# ─── DATA CLASSES ─────────────────────────────────────────────────────────────
@dataclass
class EpisodeBrief:
    number: int
    title: str
    theme: str
    lesson: str
    main_characters: list[str]
    song_title: str
    setting: str = "Sunshine Valley neighborhood"
    special_notes: str = ""


# ─── PROMPT GENERATORS ────────────────────────────────────────────────────────
class PromptGenerator:

    def character_desc(self, name: str) -> str:
        c = CHARACTERS[name.lower()]
        return f"{c['color']} toddler character ({name}), {c['design']}"

    def image_prompt(self, scene_description: str, characters: list[str], mood: str = "happy") -> str:
        char_descs = "; ".join([self.character_desc(c) for c in characters if c in CHARACTERS])
        mood_lighting = {
            "happy": "warm golden sunlight, bright and cheerful",
            "sad": "softer lighting, slightly muted colors",
            "scared": "cool blue lighting, slightly darker but still child-friendly",
            "excited": "bright saturated colors, warm afternoon glow",
            "nighttime": "soft moonlight, warm lamp light, cozy",
        }.get(mood, "warm golden lighting")

        return f"""{STYLE_BASE}, {mood_lighting}.
Scene: {scene_description}
Characters: {char_descs}"""

    def animation_prompt(self, action: str, duration: str = "3 seconds") -> str:
        return f"""Animate in {STYLE_BASE}:
{action}
Duration: {duration}. Smooth physics, gentle movement, no jarring cuts."""

    def voice_prompt(self, character: str, sample_line: str) -> str:
        c = CHARACTERS.get(character.lower())
        if not c:
            return f"Character '{character}' not found."
        return f"""ElevenLabs Voice Settings for {character.upper()}:
  Model: {c['voice_model']}
  Pitch adjustment: {c['voice_pitch']}
  Stability: {c['voice_stability']}
  Clarity/Similarity: {c['voice_clarity']}
  Style exaggeration: {c['voice_style']}
  Notes: {c['voice_notes']}

  Sample line to test voice:
  "{sample_line}"
"""

    def music_prompt(self, song_title: str, mood: str, tempo: int, key: str, duration: str, special_notes: str = "") -> str:
        return f"""Suno AI Music Prompt:
[Song title]: {song_title}
[Style]: Children's educational pop, Cocomelon/Bluey style
[Tempo]: {tempo} BPM
[Key]: {key}
[Instruments]: Ukulele lead, glockenspiel melody, handclaps, light drums, warm bass
[Vocals]: Bright child-like voices, choir of children on chorus
[Mood]: {mood}, age 2-6 appropriate, singalong friendly
[Duration]: {duration}
[Structure]: Intro → Verse 1 → Pre-chorus → Chorus → Verse 2 → Chorus → Bridge → Final Chorus → Outro
{f"[Special notes]: {special_notes}" if special_notes else ""}
"""

    def social_caption(self, episode_number: int, title: str, hook: str, lesson_emoji: str) -> str:
        return f"""🌈 Rainbow Buds Episode {episode_number}! {hook} {lesson_emoji}

Watch to find out what happens! 🌟

New episode every week — subscribe so you never miss one! 🔔

#RainbowBuds #KidsVideos #Cocomelon #KidsSongs \\
#ChildrensContent #YouTubeKids #LearningForKids \\
#ToddlerVideos #KidsCartoon #FamilyFriendly"""

    def generate_full_prompt_doc(self, brief: EpisodeBrief) -> str:
        """Generate the full AI_PROMPTS.md content for an episode."""
        chars_in_ep = brief.main_characters

        output = f"""# 🤖 AI Generation Prompts — Episode {brief.number:02d}: "{brief.title}"
**Theme:** {brief.theme} | **Lesson:** {brief.lesson}
**Main characters:** {', '.join(chars_in_ep)}

---

## 🖼️ IMAGE PROMPTS (Midjourney / DALL-E 3)

### Opening Scene
```
{self.image_prompt(
    f"Rainbow Buds characters in {brief.setting}, beginning of '{brief.title}' episode",
    chars_in_ep[:2],
    "happy"
)}
```

### Key Emotional Moment (Learning Beat)
```
{self.image_prompt(
    f"Key moment where {chars_in_ep[0].title()} learns about {brief.lesson}. "
    f"Character has a big 'aha!' expression, eyes wide with understanding.",
    chars_in_ep[:1],
    "excited"
)}
```

### Song Scene
```
{self.image_prompt(
    f"All Rainbow Buds characters singing and dancing together, celebrating {brief.lesson}. "
    f"Musical notes and colorful sparkles floating around them.",
    chars_in_ep,
    "happy"
)}
```

### Thumbnail
```
{STYLE_BASE}, extremely vibrant and eye-catching, 1280x720 landscape.
Thumbnail for episode "{brief.title}".
{self.character_desc(chars_in_ep[0])} with a huge expressive face showing excitement/joy.
Bold text overlay area at bottom. Bright solid color background related to the episode theme.
```

---

## 🎬 ANIMATION PROMPTS (Pika Labs / RunwayML / Kling AI)

### Opening Animation
```
{self.animation_prompt(
    f"Rainbow Buds logo bounces onto screen with a cheerful spring effect. "
    f"Colorful confetti falls. Characters wave hello.",
    "4 seconds"
)}
```

### Emotional Beat Animation
```
{self.animation_prompt(
    f"{chars_in_ep[0].title()} character has a slow realization moment — "
    f"eyes go wide, mouth forms an 'O', a small lightbulb or star sparkles above their head.",
    "3 seconds"
)}
```

### Song Sequence
```
{self.animation_prompt(
    f"All characters bouncing, clapping, and dancing to an upbeat song about {brief.lesson}. "
    f"Musical notes and sparkles flow around them in the air.",
    "looping 8 seconds"
)}
```

---

## 🎙️ VOICE PROMPTS (ElevenLabs)

"""
        for char in chars_in_ep:
            if char.lower() in CHARACTERS:
                sample_line = f"[Insert a key line from {char.title()}'s dialogue in this episode]"
                output += self.voice_prompt(char, sample_line) + "\n"

        output += f"""
---

## 🎵 MUSIC PROMPT (Suno AI)

```
{self.music_prompt(
    brief.song_title,
    f"Happy, uplifting, teaches {brief.lesson}",
    100,
    "C Major",
    "50 seconds",
    brief.special_notes
)}
```

---

## 📱 SOCIAL CAPTION

```
{self.social_caption(
    brief.number,
    brief.title,
    f"Today {chars_in_ep[0].title()} is learning about {brief.lesson}!",
    "✨"
)}
```
"""
        return output


# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Generate AI prompts for a Rainbow Buds episode")
    parser.add_argument("--episode", type=int, default=11, help="Episode number")
    parser.add_argument("--title", default="New Episode Title", help="Episode title")
    parser.add_argument("--theme", default="the theme of this episode", help="Episode theme")
    parser.add_argument("--lesson", default="kindness", help="Lesson of the episode")
    parser.add_argument("--characters", default="pip,rosie,blaze,dewey", help="Comma-separated character names")
    parser.add_argument("--song", default="New Song", help="Song title")
    parser.add_argument("--output", help="Output file path (optional, prints to console if not set)")
    args = parser.parse_args()

    gen = PromptGenerator()

    brief = EpisodeBrief(
        number=args.episode,
        title=args.title,
        theme=args.theme,
        lesson=args.lesson,
        main_characters=args.characters.split(","),
        song_title=args.song,
    )

    content = gen.generate_full_prompt_doc(brief)

    if args.output:
        with open(args.output, "w") as f:
            f.write(content)
        print(f"✅ Prompts written to {args.output}")
    else:
        print(content)


if __name__ == "__main__":
    main()
