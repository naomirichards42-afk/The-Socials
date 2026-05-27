#!/usr/bin/env python3
"""
PixelNarrator — Weekly Content Calendar Generator
===================================================
Generates a weekly content plan based on your available stories and clips.
Outputs a ready-to-follow schedule.

Setup:
    pip install rich   (optional, for prettier output)
    python content_calendar.py
"""

from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import Optional
import json
import random


# ─── DATA CLASSES ─────────────────────────────────────────────────────────────
@dataclass
class ContentItem:
    title: str
    content_type: str      # "reddit_story", "streamer_clip", "gaming_moment"
    platform: list[str]    # ["tiktok", "instagram", "youtube"]
    format: str            # "short" or "long"
    duration_target: str   # e.g. "60s", "10 min"
    status: str = "planned"  # planned, recorded, edited, scheduled, posted
    notes: str = ""


@dataclass
class DaySchedule:
    date: datetime
    posts: list[ContentItem] = field(default_factory=list)

    def day_name(self) -> str:
        return self.date.strftime("%A, %B %d")


# ─── CALENDAR GENERATOR ───────────────────────────────────────────────────────
class ContentCalendar:

    def __init__(self, start_date: Optional[datetime] = None):
        self.start_date = start_date or datetime.now()
        # Move to Monday of the current week
        days_to_monday = self.start_date.weekday()
        self.week_start = self.start_date - timedelta(days=days_to_monday)

    def generate_week(
        self,
        reddit_stories: list[str] = None,
        streamer_clips: list[str] = None,
    ) -> list[DaySchedule]:
        """
        Generate a full week of content.

        Args:
            reddit_stories: List of story titles you have ready
            streamer_clips: List of clip titles/sources you have ready

        Returns:
            List of DaySchedule objects for the week
        """
        if not reddit_stories:
            reddit_stories = [
                "Story 1 — AITA for [your story]",
                "Story 2 — TIFU by [your story]",
            ]

        if not streamer_clips:
            streamer_clips = [
                "Clip 1 — Streamer fails",
                "Clip 2 — Best gaming moment",
            ]

        week = []

        for day_num in range(7):
            date = self.week_start + timedelta(days=day_num)
            day = DaySchedule(date=date)

            if day_num == 0:  # Monday
                day.posts = [
                    ContentItem(
                        title=random.choice(streamer_clips),
                        content_type="streamer_clip",
                        platform=["youtube_shorts"],
                        format="short",
                        duration_target="30-60s",
                        notes="Upload as YouTube Short first",
                    ),
                    ContentItem(
                        title="Repurpose Monday Short → Instagram",
                        content_type="streamer_clip",
                        platform=["instagram"],
                        format="short",
                        duration_target="30-60s",
                        notes="Same video as YouTube Short",
                    ),
                    ContentItem(
                        title="Gaming moment/fail clip",
                        content_type="gaming_moment",
                        platform=["tiktok"],
                        format="short",
                        duration_target="30-60s",
                        notes="Different content for TikTok",
                    ),
                ]

            elif day_num == 1:  # Tuesday
                day.posts = [
                    ContentItem(
                        title=f"{reddit_stories[0]} — Part 1",
                        content_type="reddit_story",
                        platform=["tiktok"],
                        format="short",
                        duration_target="60s",
                        notes="Hook + beginning of story only. End on cliffhanger.",
                    ),
                    ContentItem(
                        title="Instagram Story — 'Part 1 is LIVE on TikTok'",
                        content_type="reddit_story",
                        platform=["instagram"],
                        format="story",
                        duration_target="15s",
                        notes="Story post driving to TikTok",
                    ),
                    ContentItem(
                        title="Minecraft parkour clip (30s, no narration)",
                        content_type="minecraft_parkour",
                        platform=["youtube_shorts"],
                        format="short",
                        duration_target="30s",
                        notes="Just satisfying parkour footage with lo-fi music",
                    ),
                ]

            elif day_num == 2:  # Wednesday
                day.posts = [
                    ContentItem(
                        title=f"{reddit_stories[0]} — Part 2 (conclusion)",
                        content_type="reddit_story",
                        platform=["tiktok"],
                        format="short",
                        duration_target="60-90s",
                        notes="Resolution + top Reddit comments",
                    ),
                    ContentItem(
                        title="Streamer clip compilation",
                        content_type="streamer_clip",
                        platform=["instagram"],
                        format="short",
                        duration_target="60-90s",
                        notes="3-4 clips compiled",
                    ),
                    ContentItem(
                        title="Gaming moment",
                        content_type="gaming_moment",
                        platform=["youtube_shorts"],
                        format="short",
                        duration_target="30-60s",
                    ),
                ]

            elif day_num == 3:  # Thursday
                day.posts = [
                    ContentItem(
                        title="Fresh streamer clip",
                        content_type="streamer_clip",
                        platform=["tiktok"],
                        format="short",
                        duration_target="60s",
                    ),
                    ContentItem(
                        title="Repurpose Tuesday TikTok → Instagram Reel",
                        content_type="reddit_story",
                        platform=["instagram"],
                        format="short",
                        duration_target="60s",
                        notes="Tuesday's Part 1 TikTok, reposted as Reel",
                    ),
                    ContentItem(
                        title="Repurpose Wednesday Reel → YouTube Short",
                        content_type="streamer_clip",
                        platform=["youtube_shorts"],
                        format="short",
                        duration_target="60s",
                    ),
                ]

            elif day_num == 4:  # Friday — BIG DAY
                story = reddit_stories[0] if len(reddit_stories) >= 1 else "Story TBD"
                day.posts = [
                    ContentItem(
                        title=f"LONG FORM: {story} | Minecraft Parkour",
                        content_type="reddit_story",
                        platform=["youtube"],
                        format="long",
                        duration_target="8-15 min",
                        notes="Main YouTube upload of the week. Post at 3-5 PM.",
                    ),
                    ContentItem(
                        title=f"Hook clip from Friday's video",
                        content_type="reddit_story",
                        platform=["tiktok"],
                        format="short",
                        duration_target="60s",
                        notes="Best 60s from the long video. Add CTA: 'Full story on YouTube'",
                    ),
                    ContentItem(
                        title="Hook clip from Friday's video",
                        content_type="reddit_story",
                        platform=["instagram"],
                        format="short",
                        duration_target="60s",
                        notes="Same clip as TikTok, posted 2h later",
                    ),
                ]

            elif day_num == 5:  # Saturday
                day.posts = [
                    ContentItem(
                        title="High-energy streamer clip",
                        content_type="streamer_clip",
                        platform=["tiktok"],
                        format="short",
                        duration_target="60s",
                        notes="Saturday = high engagement. Post your most hype clip.",
                    ),
                    ContentItem(
                        title="Gaming moments compilation",
                        content_type="gaming_moment",
                        platform=["instagram"],
                        format="short",
                        duration_target="60-90s",
                    ),
                    ContentItem(
                        title="Clip from Friday's long video",
                        content_type="reddit_story",
                        platform=["youtube_shorts"],
                        format="short",
                        duration_target="60s",
                        notes="Second clip cut from Friday's video",
                    ),
                ]

            elif day_num == 6:  # Sunday — lighter day
                story2 = reddit_stories[1] if len(reddit_stories) > 1 else reddit_stories[0]
                day.posts = [
                    ContentItem(
                        title=f"Short story: {story2}",
                        content_type="reddit_story",
                        platform=["tiktok"],
                        format="short",
                        duration_target="3-5 min",
                        notes="If story is short enough, post the whole thing as one TikTok",
                    ),
                    ContentItem(
                        title="Instagram Story — teaser for next week",
                        content_type="gaming_moment",
                        platform=["instagram"],
                        format="story",
                        duration_target="15s",
                        notes="'Something CRAZY coming this week... 👀'",
                    ),
                ]

            week.append(day)

        return week

    def print_calendar(self, week: list[DaySchedule]) -> None:
        """Print a formatted weekly calendar."""
        print(f"\n{'='*65}")
        print(f"📅 WEEKLY CONTENT CALENDAR — PixelNarrator")
        print(f"   Week of {week[0].day_name()}")
        print(f"{'='*65}")

        total_posts = sum(len(day.posts) for day in week)
        print(f"\n📊 Total posts this week: {total_posts}\n")

        for day in week:
            if not day.posts:
                continue
            print(f"\n{'─'*65}")
            print(f"📆 {day.day_name().upper()}")
            print(f"{'─'*65}")

            for i, post in enumerate(day.posts, 1):
                platforms_str = " + ".join([p.upper() for p in post.platform])
                print(f"\n  {i}. [{platforms_str}] {post.title}")
                print(f"     Type: {post.content_type.replace('_', ' ').title()}")
                print(f"     Format: {post.format} ({post.duration_target})")
                if post.notes:
                    print(f"     💡 {post.notes}")
                print(f"     Status: {'⬜' if post.status == 'planned' else '✅'} {post.status.upper()}")

        print(f"\n{'='*65}")

    def export_to_json(self, week: list[DaySchedule], filename: str = "content_calendar.json") -> None:
        """Export the calendar to JSON for use with scheduling tools."""
        data = {
            "week_generated": datetime.now().isoformat(),
            "week_start": week[0].date.strftime("%Y-%m-%d"),
            "week_end": week[-1].date.strftime("%Y-%m-%d"),
            "total_posts": sum(len(day.posts) for day in week),
            "days": [],
        }

        for day in week:
            day_data = {
                "date": day.date.strftime("%Y-%m-%d"),
                "day_name": day.date.strftime("%A"),
                "posts": [
                    {
                        "title": post.title,
                        "type": post.content_type,
                        "platforms": post.platform,
                        "format": post.format,
                        "duration": post.duration_target,
                        "status": post.status,
                        "notes": post.notes,
                    }
                    for post in day.posts
                ],
            }
            data["days"].append(day_data)

        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print(f"\n✅ Calendar exported to {filename}")
        print("   Import this into Notion, Trello, or your scheduling tool of choice.")

    def print_production_checklist(self, week: list[DaySchedule]) -> None:
        """Print what needs to be produced this week."""
        print(f"\n{'='*65}")
        print(f"🎬 PRODUCTION CHECKLIST — What to make this week")
        print(f"{'='*65}\n")

        print("📹 LONG FORM (record once, use all week):")
        long_form = [p for d in week for p in d.posts if p.format == "long"]
        for item in long_form:
            print(f"  ⬜ {item.title}")

        print("\n✂️ SHORTS/REELS (batch record in one session):")
        short_form = [p for d in week for p in d.posts
                      if p.format == "short" and "repurpose" not in p.title.lower()
                      and "story" not in p.content_type]
        seen = set()
        for item in short_form:
            if item.title not in seen:
                seen.add(item.title)
                print(f"  ⬜ {item.title} ({'/'.join(item.platform)})")

        print("\n♻️ REPURPOSED (these are free — same content, new platform):")
        repurposed = [p for d in week for p in d.posts if "repurpose" in p.title.lower()]
        for item in repurposed:
            print(f"  ✅ {item.title}")

        print("\n📖 REDDIT STORIES (find these with reddit_scraper.py):")
        stories = [p for d in week for p in d.posts if p.content_type == "reddit_story"]
        unique_stories = list({p.title.split(" — ")[0] for p in stories
                               if "hook clip" not in p.title.lower() and "repurpose" not in p.title.lower()})
        for story in unique_stories:
            print(f"  ⬜ {story}")


# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    print("🎮 PixelNarrator — Weekly Content Calendar")
    print("=" * 40)

    # Replace these with your actual content for the week
    my_stories = [
        "AITA for kicking my roommate out after finding out what they did",
        "TIFU by accidentally telling my boss's secret at the company party",
    ]

    my_clips = [
        "xQc goes insane on stream",
        "Speed does the impossible in Minecraft",
        "Streamer rage quits during final boss",
    ]

    calendar = ContentCalendar()
    week = calendar.generate_week(
        reddit_stories=my_stories,
        streamer_clips=my_clips,
    )

    calendar.print_calendar(week)
    calendar.print_production_checklist(week)
    calendar.export_to_json(week)

    print("\n🚀 Ready to go! Follow this schedule and post consistently.")
    print("   Remember: Consistency > perfection. Post even if it's not perfect.")


if __name__ == "__main__":
    main()
