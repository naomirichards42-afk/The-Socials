#!/usr/bin/env python3
"""
Rainbow Buds — Episode Planner
=================================
Given a theme or lesson, generates a complete episode outline:
- Title, summary, scene breakdown, song concept, and story arc connection.

Usage:
    python episode_planner.py
    python episode_planner.py --theme "Pip is afraid to try new food"
    python episode_planner.py --lesson "courage" --character pip
"""

import argparse
import random
from dataclasses import dataclass, field


# ─── EPISODE TEMPLATES ────────────────────────────────────────────────────────

LESSON_SONG_MAP = {
    "sharing":         ("Sharing Song",      "upbeat", "The joy of giving and receiving"),
    "patience":        ("Wait and See",       "gentle", "Good things come to those who wait"),
    "teamwork":        ("Together We Can",    "upbeat", "We can do more together than alone"),
    "bravery":         ("Brave Little Me",    "uplifting", "Being brave means doing it scared"),
    "kindness":        ("Be Kind Today",      "warm", "Small acts of kindness change everything"),
    "apology":         ("I'm Sorry",          "soft", "Saying sorry takes courage and love"),
    "gratitude":       ("Thank You Song",     "bright", "Appreciate the people and things around you"),
    "creativity":      ("Make Something New", "playful", "Everyone can make something beautiful"),
    "perseverance":    ("Keep On Trying",     "energetic", "Don't give up when things are hard"),
    "honesty":         ("Tell the Truth",     "gentle", "Honesty always feels better"),
    "empathy":         ("I Understand",       "soft", "Caring about how others feel"),
    "responsibility":  ("My Job to Do",       "upbeat", "Taking care of your own things"),
    "curiosity":       ("Ask Why!",           "bubbly", "Questions lead to amazing discoveries"),
    "friendship":      ("My Best Friend",     "warm", "What makes a true friend"),
    "courage":         ("Step Forward",       "uplifting", "Taking that first brave step"),
    "listening":       ("Hear With Your Heart", "gentle", "Listening is a superpower"),
    "trying new things": ("Give It a Try",   "playful", "New things can be wonderfully surprising"),
    "missing someone": ("I Miss You Song",   "bittersweet", "It's okay to miss people you love"),
    "being different": ("We're All Special", "celebratory", "Our differences make us wonderful"),
    "helping others":  ("Lend a Hand",       "warm", "Helping feels amazing"),
}

CHARACTER_STRENGTHS = {
    "pip":   ["learning new things", "asking questions", "reading", "exploring"],
    "rosie": ["caring for animals", "gardening", "being gentle", "noticing feelings"],
    "blaze": ["running and jumping", "dancing", "being energetic", "competing"],
    "dewey": ["music", "rhythm", "creativity", "performing"],
}

CHARACTER_WEAKNESSES = {
    "pip":   ["giving up when frustrated", "sharing", "being patient with mistakes"],
    "rosie": ["loud situations", "speaking up for herself", "dealing with loss"],
    "blaze": ["losing", "slowing down", "thinking before acting", "saying sorry"],
    "dewey": ["performing in front of crowds", "sharing their music", "asking for help"],
}

SETTINGS = [
    "the Buds' house (kitchen, living room, backyard)",
    "Sunshine Valley Park",
    "the Neighborhood School",
    "Grammy & Grandpa's Cottage",
    "Rosie's Garden",
    "the park playground",
    "the neighborhood store",
    "Dewey's music corner in the backyard",
    "the Big Stage in the park",
]


@dataclass
class SceneOutline:
    number: int
    location: str
    description: str
    characters: list[str]
    emotional_beat: str
    duration: str = "30-45 seconds"


@dataclass
class EpisodeOutline:
    number: int
    title: str
    main_character: str
    lesson: str
    summary: str
    song_title: str
    song_mood: str
    setting: str
    scenes: list[SceneOutline] = field(default_factory=list)
    arc_connection: str = ""
    song_theme: str = ""


# ─── PLANNER ──────────────────────────────────────────────────────────────────
class EpisodePlanner:

    def plan_episode(
        self,
        theme: str,
        lesson: str,
        main_character: str = "pip",
        episode_number: int = 11,
    ) -> EpisodeOutline:

        lesson_lower = lesson.lower()
        song_info = LESSON_SONG_MAP.get(
            lesson_lower,
            (f"{lesson.title()} Song", "upbeat", f"Learning about {lesson}")
        )
        song_title, song_mood, song_theme = song_info

        setting = random.choice(SETTINGS)
        char_name = main_character.title()

        summary = (
            f"{char_name} faces a situation involving {theme}. "
            f"At first, things don't go as planned — {char_name} struggles with {lesson}. "
            f"With help from friends and family, {char_name} discovers that {song_theme.lower()}. "
            f"The episode ends with a celebration and a song about {lesson}."
        )

        title = f"{char_name} and the {theme.title()}"

        scenes = [
            SceneOutline(
                number=1,
                location=setting,
                description=f"Opening: {char_name} is introduced in {setting}. The episode's central challenge is introduced naturally.",
                characters=[main_character, "mama"],
                emotional_beat="curious/excited → first sign of trouble",
                duration="30 seconds",
            ),
            SceneOutline(
                number=2,
                location=setting,
                description=f"Rising conflict: {char_name} tries to handle the {theme} situation and struggles. Friends arrive.",
                characters=[main_character, "rosie", "blaze"],
                emotional_beat="frustrated/confused",
                duration="40 seconds",
            ),
            SceneOutline(
                number=3,
                location=setting,
                description=f"Low point: Things get worse. {char_name} feels like giving up or is upset. One friend says something that plants the seed of the lesson.",
                characters=[main_character, "dewey"],
                emotional_beat="sad/discouraged → tiny spark of hope",
                duration="35 seconds",
            ),
            SceneOutline(
                number=4,
                location=setting,
                description=f"THE SONG: All four kids sing about {lesson} together. Upbeat, fun, message is clear.",
                characters=["pip", "rosie", "blaze", "dewey"],
                emotional_beat="joyful, energetic, singalong",
                duration="50 seconds (song)",
            ),
            SceneOutline(
                number=5,
                location=setting,
                description=f"Resolution: {char_name} applies the lesson and succeeds. Everything comes together. Mama or Papa has a warm observation at the end.",
                characters=[main_character, "mama", "papa"],
                emotional_beat="proud, warm, resolved",
                duration="30 seconds",
            ),
            SceneOutline(
                number=6,
                location=setting,
                description="Ending: All four kids together, happy. A small moment that seeds the NEXT episode (arc continuity).",
                characters=["pip", "rosie", "blaze", "dewey"],
                emotional_beat="happy, cozy, slightly anticipatory",
                duration="20 seconds",
            ),
        ]

        return EpisodeOutline(
            number=episode_number,
            title=title,
            main_character=main_character,
            lesson=lesson,
            summary=summary,
            song_title=song_title,
            song_mood=song_mood,
            song_theme=song_theme,
            setting=setting,
            scenes=scenes,
            arc_connection=f"This episode furthers {char_name}'s season arc. Remember to include a small callback to the previous episode and plant a seed for the next.",
        )

    def print_outline(self, ep: EpisodeOutline) -> None:
        print(f"\n{'='*65}")
        print(f"🌈 RAINBOW BUDS — EPISODE {ep.number:02d} OUTLINE")
        print(f"{'='*65}")
        print(f"\n📺 Title:           {ep.title}")
        print(f"🎯 Main Character:  {ep.main_character.title()}")
        print(f"💡 Lesson:          {ep.lesson.title()}")
        print(f"📍 Setting:         {ep.setting}")
        print(f"🎵 Song:            '{ep.song_title}' ({ep.song_mood} mood)")
        print(f"\n📝 Summary:\n   {ep.summary}")
        print(f"\n🎬 SCENE BREAKDOWN:")
        print(f"{'─'*65}")

        for scene in ep.scenes:
            print(f"\n  Scene {scene.number} [{scene.duration}]")
            print(f"  📍 Location: {scene.location}")
            print(f"  👥 Characters: {', '.join(c.title() for c in scene.characters)}")
            print(f"  🎭 Emotional beat: {scene.emotional_beat}")
            print(f"  📋 {scene.description}")

        print(f"\n🔗 Arc Note: {ep.arc_connection}")
        print(f"\n✅ Next steps:")
        print(f"   1. Write full SCRIPT.md for this outline")
        print(f"   2. Write SONG.md with full lyrics for '{ep.song_title}'")
        print(f"   3. Run prompt_generator.py to get AI_PROMPTS.md")
        print(f"{'='*65}\n")

    def export_outline(self, ep: EpisodeOutline, filename: str) -> None:
        content = f"""# 📺 Episode {ep.number:02d} Outline — "{ep.title}"
**Main Character:** {ep.main_character.title()} | **Lesson:** {ep.lesson.title()}
**Song:** "{ep.song_title}" ({ep.song_mood})

## Summary
{ep.summary}

## Scene Breakdown

"""
        for scene in ep.scenes:
            content += f"""### Scene {scene.number} ({scene.duration})
- **Location:** {scene.location}
- **Characters:** {', '.join(c.title() for c in scene.characters)}
- **Emotional beat:** {scene.emotional_beat}
- {scene.description}

"""
        content += f"## Arc Note\n{ep.arc_connection}\n"

        with open(filename, "w") as f:
            f.write(content)
        print(f"✅ Outline saved to {filename}")


# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Plan a new Rainbow Buds episode")
    parser.add_argument("--theme", default="trying something new for the first time", help="Episode theme")
    parser.add_argument("--lesson", default="courage", help="Lesson of the episode")
    parser.add_argument("--character", default="pip", choices=list(CHARACTER_STRENGTHS.keys()), help="Main character")
    parser.add_argument("--episode", type=int, default=11, help="Episode number")
    parser.add_argument("--output", help="Save outline to a file")
    args = parser.parse_args()

    planner = EpisodePlanner()
    outline = planner.plan_episode(
        theme=args.theme,
        lesson=args.lesson,
        main_character=args.character,
        episode_number=args.episode,
    )

    planner.print_outline(outline)

    if args.output:
        planner.export_outline(outline, args.output)


if __name__ == "__main__":
    main()
