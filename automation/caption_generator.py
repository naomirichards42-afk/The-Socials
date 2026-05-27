#!/usr/bin/env python3
"""
PixelNarrator — Caption & Hashtag Generator
=============================================
Generates optimized captions, titles, and hashtags for all 3 platforms.

Setup:
    pip install anthropic  (optional, for AI-enhanced captions)
    OR use the template-based system below (no API key needed)
"""

import random
from dataclasses import dataclass
from enum import Enum


# ─── ENUMS ────────────────────────────────────────────────────────────────────
class ContentType(Enum):
    REDDIT_STORY = "reddit_story"
    STREAMER_CLIP = "streamer_clip"
    GAMING_MOMENT = "gaming_moment"
    MINECRAFT_PARKOUR = "minecraft_parkour"


class Platform(Enum):
    TIKTOK = "tiktok"
    INSTAGRAM = "instagram"
    YOUTUBE = "youtube"
    YOUTUBE_SHORTS = "youtube_shorts"


# ─── HASHTAG BANKS ────────────────────────────────────────────────────────────
HASHTAGS = {
    "core_gaming": [
        "#gaming", "#gamer", "#gamingvideos", "#gamingcommunity",
        "#videogames", "#gaminglife",
    ],
    "minecraft": [
        "#minecraft", "#minecraftparkour", "#minecraftclips",
        "#minecraftvideos", "#minecraftgaming", "#mcparkour",
    ],
    "reddit": [
        "#redditstories", "#redditnarration", "#reddit",
        "#redditreadings", "#aita", "#truestory",
    ],
    "streamer": [
        "#twitch", "#twitchclips", "#streamerhighlights",
        "#twitchstreamer", "#streamerclips", "#livestream",
    ],
    "viral": [
        "#fyp", "#foryou", "#foryoupage", "#viral", "#trending",
    ],
    "story": [
        "#storytime", "#truecrime", "#crazystory", "#storys",
        "#mustwatch",
    ],
    "shorts": [
        "#shorts", "#short", "#ytshorts", "#youtubeshorts",
    ],
}

# ─── CAPTION TEMPLATES ────────────────────────────────────────────────────────
CAPTION_TEMPLATES = {
    ContentType.REDDIT_STORY: {
        Platform.TIKTOK: [
            "🎮 This Reddit story is WILD 😭 | Minecraft parkour + story\n\n[STORY TITLE]\n\n#redditstories #minecraft #fyp #minecraftparkour #gaming",
            "POV: You're watching Minecraft parkour while someone's life falls apart 😭\n\n[STORY TITLE]\n\nFollow for more stories 🔔 #reddit #minecraft #storytime #fyp",
            "Can't stop watching this 🎮 [STORY TITLE]\n\nFollow @PixelNarrator for daily stories 🔥 #redditstories #minecraftparkour #fyp",
        ],
        Platform.INSTAGRAM: [
            "🎮 New Reddit story just dropped!\n\n[STORY TITLE]\n\nWatch the full story 👆 (link in bio for full YouTube version)\n\n#redditstories #minecraft #minecraftparkour #gamingvideos #reels #fyp #gamingreels #redditreadings",
            "This one had me SHOCKED 😭\n\n[STORY TITLE]\n\nFollow @PixelNarrator for daily gaming stories 🔔\n\n#minecraft #redditstories #minecraftclips #gaming #reels #viral #storytime",
        ],
        Platform.YOUTUBE: [
            "[STORY TITLE] | Reddit Story Narration Over Minecraft Parkour",
            "I Found The Most [EMOTION] Story On Reddit... | Minecraft Parkour",
            "[STORY TITLE] | r/[SUBREDDIT] | PixelNarrator",
        ],
    },

    ContentType.STREAMER_CLIP: {
        Platform.TIKTOK: [
            "This streamer is NOT okay 😭💀\n\n#twitch #twitchclips #gaming #fyp #streamer",
            "Chat was NOT ready for this 😭🔥\n\n#livestream #twitchfails #gaming #fyp #streamerclips",
            "The clip everyone's talking about 💀\n\n#twitch #gaming #viral #fyp #twitchclips",
        ],
        Platform.INSTAGRAM: [
            "This streamer moment had everyone screaming 😭\n\nCredit: @[STREAMER]\n\n#twitch #twitchclips #gaming #streamerhighlights #reels #viral #fyp",
            "Nobody saw this coming 💀🎮\n\nCredit: @[STREAMER] on Twitch\n\n#gaming #twitchclips #streamer #reels #gamingclips #viral",
        ],
        Platform.YOUTUBE_SHORTS: [
            "This Streamer Just Lost It... 💀 (Credit: @[STREAMER])",
            "The Most Insane Streamer Moment of 2025 🎮",
        ],
    },

    ContentType.GAMING_MOMENT: {
        Platform.TIKTOK: [
            "Gamers will understand the pain 😭\n\n#gaming #gamer #gamingfails #fyp #gamingmoments",
            "One in a million. Caught on camera 🎯\n\n#gaming #viral #fyp #gamingclips",
            "This is why I don't play ranked 😭💀\n\n#gaming #gamer #fyp #ranked #gaminglife",
        ],
        Platform.INSTAGRAM: [
            "This moment had me dying 💀🎮\n\n#gaming #gamer #gamingfails #gamingmoments #reels #fyp #viral",
        ],
    },
}

# ─── YOUTUBE TITLE & DESCRIPTION ──────────────────────────────────────────────
YOUTUBE_DESCRIPTIONS = {
    ContentType.REDDIT_STORY: """
{title}

Watch the full Reddit story narrated over Minecraft parkour footage.

📖 Story from: {subreddit}
🔗 Original post: {reddit_url}

─────────────────────────────────────────────────
🔔 SUBSCRIBE for daily Reddit stories & gaming content
📱 TikTok: @PixelNarrator
📸 Instagram: @PixelNarrator
─────────────────────────────────────────────────

Credit for parkour footage: Recorded in-game
Music: [Music name] — [Music source]

Tags: minecraft parkour reddit story, reddit narration minecraft,
gaming stories, aita minecraft, reddit readings 2025,
faceless gaming channel, minecraft background gameplay
""",

    ContentType.STREAMER_CLIP: """
{title}

Streamer highlights and best moments compiled for you!

🎮 All clips credited to their original creators:
{credits}

─────────────────────────────────────────────────
🔔 SUBSCRIBE for daily gaming clips & Reddit stories
📱 TikTok: @PixelNarrator
📸 Instagram: @PixelNarrator
─────────────────────────────────────────────────

Music: [Music name] — [Music source]

Tags: streamer clips compilation, twitch highlights 2025,
best streamer moments, gaming clips, funny streamer moments
""",
}


# ─── CAPTION GENERATOR ────────────────────────────────────────────────────────
@dataclass
class VideoInfo:
    content_type: ContentType
    title: str
    subreddit: str = "AmItheAsshole"
    reddit_url: str = ""
    streamer_name: str = ""
    emotion: str = "INSANE"


class CaptionGenerator:

    def get_caption(self, video: VideoInfo, platform: Platform) -> str:
        """Get a caption for the given platform and content type."""
        templates = CAPTION_TEMPLATES.get(video.content_type, {})
        platform_templates = templates.get(platform, [])

        if not platform_templates:
            return self._fallback_caption(video, platform)

        caption = random.choice(platform_templates)

        # Fill in placeholders
        caption = caption.replace("[STORY TITLE]", video.title)
        caption = caption.replace("[SUBREDDIT]", video.subreddit)
        caption = caption.replace("[STREAMER]", video.streamer_name)
        caption = caption.replace("[EMOTION]", video.emotion)

        return caption

    def get_youtube_title(self, video: VideoInfo) -> str:
        """Generate a YouTube title."""
        if video.content_type == ContentType.REDDIT_STORY:
            templates = [
                f"{video.title} | Reddit Story + Minecraft Parkour",
                f"r/{video.subreddit}: {video.title[:60]}",
                f"I Can't Believe This Story... | r/{video.subreddit}",
                f"{video.title} | PixelNarrator",
            ]
        else:
            templates = [
                f"{video.title} | PixelNarrator",
                f"This Is Insane... | Gaming Clips #shorts",
            ]

        return random.choice(templates)

    def get_youtube_description(self, video: VideoInfo, credits: str = "") -> str:
        """Generate a full YouTube description."""
        template = YOUTUBE_DESCRIPTIONS.get(
            video.content_type,
            YOUTUBE_DESCRIPTIONS[ContentType.REDDIT_STORY]
        )
        return template.format(
            title=video.title,
            subreddit=f"r/{video.subreddit}",
            reddit_url=video.reddit_url,
            credits=credits or f"@{video.streamer_name}",
        )

    def get_hashtags(self, content_type: ContentType, platform: Platform, count: int = 5) -> str:
        """Generate platform-optimized hashtags."""
        if platform == Platform.TIKTOK:
            # TikTok: 3-5 hashtags max
            count = min(count, 5)
        elif platform == Platform.INSTAGRAM:
            # Instagram: 5-10 hashtags for Reels
            count = min(count, 10)

        pool = list(HASHTAGS["viral"])  # Always include viral tags

        if content_type == ContentType.REDDIT_STORY:
            pool += HASHTAGS["reddit"] + HASHTAGS["minecraft"] + HASHTAGS["story"]
        elif content_type == ContentType.STREAMER_CLIP:
            pool += HASHTAGS["streamer"] + HASHTAGS["core_gaming"]
        else:
            pool += HASHTAGS["core_gaming"] + HASHTAGS["minecraft"]

        if platform in [Platform.YOUTUBE_SHORTS, Platform.YOUTUBE]:
            pool += HASHTAGS["shorts"]

        # Deduplicate and pick randomly
        pool = list(set(pool))
        selected = random.sample(pool, min(count, len(pool)))
        return " ".join(selected)

    def _fallback_caption(self, video: VideoInfo, platform: Platform) -> str:
        return f"🎮 {video.title}\n\nFollow @PixelNarrator for more!\n{self.get_hashtags(video.content_type, platform)}"

    def print_all_captions(self, video: VideoInfo) -> None:
        """Print captions for all platforms."""
        print(f"\n{'='*60}")
        print(f"📝 Captions for: {video.title[:50]}")
        print(f"{'='*60}")

        platforms = [Platform.TIKTOK, Platform.INSTAGRAM, Platform.YOUTUBE]
        for platform in platforms:
            print(f"\n--- {platform.value.upper()} ---")
            print(self.get_caption(video, platform))

        if video.content_type == ContentType.REDDIT_STORY:
            print(f"\n--- YOUTUBE TITLE ---")
            print(self.get_youtube_title(video))
            print(f"\n--- YOUTUBE DESCRIPTION (template) ---")
            print(self.get_youtube_description(video)[:400] + "...")


# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    print("🎮 PixelNarrator — Caption Generator")
    print("=" * 40)

    generator = CaptionGenerator()

    # Example: Reddit story
    reddit_video = VideoInfo(
        content_type=ContentType.REDDIT_STORY,
        title="AITA for cutting off my entire family after finding out their secret?",
        subreddit="AmItheAsshole",
        reddit_url="https://reddit.com/r/AmItheAsshole/...",
    )
    generator.print_all_captions(reddit_video)

    print("\n" + "="*60)

    # Example: Streamer clip
    streamer_video = VideoInfo(
        content_type=ContentType.STREAMER_CLIP,
        title="Streamer Has Complete Meltdown on Stream",
        streamer_name="ExampleStreamer",
    )
    generator.print_all_captions(streamer_video)


if __name__ == "__main__":
    main()
