#!/usr/bin/env python3
"""
PixelNarrator — Reddit Story Scraper
=====================================
Finds the best Reddit stories for narration content.
Filters by engagement, length, and content type.

Setup:
    pip install praw rich

Reddit API Setup (free):
    1. Go to https://www.reddit.com/prefs/apps
    2. Create app → choose "script"
    3. Copy client_id, client_secret
    4. Add them to the config below or use a .env file
"""

import praw
import json
import re
from datetime import datetime
from dataclasses import dataclass, field
from typing import Optional

# ─── CONFIG ───────────────────────────────────────────────────────────────────
REDDIT_CLIENT_ID = "YOUR_CLIENT_ID"           # From reddit.com/prefs/apps
REDDIT_CLIENT_SECRET = "YOUR_CLIENT_SECRET"   # From reddit.com/prefs/apps
REDDIT_USER_AGENT = "PixelNarrator/1.0 (story scraper)"

# Target subreddits for story content
STORY_SUBREDDITS = [
    "AmItheAsshole",
    "tifu",
    "confession",
    "relationship_advice",
    "offmychest",
    "TrueOffMyChest",
    "ProRevenge",
    "MaliciousCompliance",
    "EntitledParents",
    "survivinginfidelity",
    "NuclearRevenge",
]

# Subreddits for gaming clips
GAMING_SUBREDDITS = [
    "LivestreamFail",
    "gaming",
    "Minecraft",
    "apexlegends",
    "FortNiteBR",
]

# Min/max word counts for narration (too short = boring, too long = too much)
MIN_WORD_COUNT = 300
MAX_WORD_COUNT = 2000

# Minimum engagement score
MIN_SCORE = 1000


# ─── DATA CLASSES ─────────────────────────────────────────────────────────────
@dataclass
class RedditStory:
    title: str
    subreddit: str
    score: int
    url: str
    text: str
    word_count: int
    num_comments: int
    created_utc: float
    has_update: bool = False
    update_text: str = ""
    top_comments: list = field(default_factory=list)

    def estimated_duration_minutes(self) -> float:
        """Estimate narration duration at 150 words/minute."""
        return round(self.word_count / 150, 1)

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "subreddit": f"r/{self.subreddit}",
            "score": self.score,
            "url": self.url,
            "word_count": self.word_count,
            "estimated_duration": f"{self.estimated_duration_minutes()} min",
            "num_comments": self.num_comments,
            "has_update": self.has_update,
            "text_preview": self.text[:300] + "...",
        }


# ─── SCRAPER ──────────────────────────────────────────────────────────────────
class RedditStoryScraper:

    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=REDDIT_CLIENT_ID,
            client_secret=REDDIT_CLIENT_SECRET,
            user_agent=REDDIT_USER_AGENT,
        )

    def count_words(self, text: str) -> int:
        return len(text.split())

    def has_update_post(self, submission) -> tuple[bool, str]:
        """Check if the OP posted an update in comments."""
        update_keywords = ["update:", "UPDATE:", "edit:", "EDIT:", "final update"]
        for comment in submission.comments[:20]:
            if hasattr(comment, "body"):
                body_lower = comment.body.lower()
                if any(k.lower() in body_lower for k in update_keywords):
                    if comment.author == submission.author:
                        return True, comment.body
        return False, ""

    def get_top_comments(self, submission, limit: int = 5) -> list[str]:
        """Get the top comments for the 'Reddit reacts' section."""
        comments = []
        submission.comments.replace_more(limit=0)
        for comment in submission.comments[:limit]:
            if hasattr(comment, "body") and len(comment.body) > 20:
                comments.append(f"u/{comment.author}: {comment.body[:200]}")
        return comments

    def fetch_stories(
        self,
        subreddits: Optional[list[str]] = None,
        time_filter: str = "week",
        limit: int = 10,
    ) -> list[RedditStory]:
        """
        Fetch and filter Reddit stories suitable for narration.

        Args:
            subreddits: List of subreddit names (defaults to STORY_SUBREDDITS)
            time_filter: 'day', 'week', 'month', 'year', 'all'
            limit: Number of posts to check per subreddit

        Returns:
            List of RedditStory objects, sorted by score
        """
        if subreddits is None:
            subreddits = STORY_SUBREDDITS

        stories = []

        for sub_name in subreddits:
            print(f"  Scanning r/{sub_name}...")
            try:
                subreddit = self.reddit.subreddit(sub_name)

                for submission in subreddit.top(time_filter=time_filter, limit=limit):
                    # Skip if no text body
                    if not submission.selftext or submission.selftext == "[removed]":
                        continue

                    text = submission.selftext
                    word_count = self.count_words(text)

                    # Filter by length
                    if word_count < MIN_WORD_COUNT or word_count > MAX_WORD_COUNT:
                        continue

                    # Filter by score
                    if submission.score < MIN_SCORE:
                        continue

                    # Check for updates
                    has_update, update_text = self.has_update_post(submission)

                    # Get top comments
                    top_comments = self.get_top_comments(submission)

                    story = RedditStory(
                        title=submission.title,
                        subreddit=sub_name,
                        score=submission.score,
                        url=f"https://reddit.com{submission.permalink}",
                        text=text,
                        word_count=word_count,
                        num_comments=submission.num_comments,
                        created_utc=submission.created_utc,
                        has_update=has_update,
                        update_text=update_text,
                        top_comments=top_comments,
                    )
                    stories.append(story)

            except Exception as e:
                print(f"  ⚠️  Error fetching r/{sub_name}: {e}")
                continue

        # Sort by score (highest first)
        stories.sort(key=lambda s: s.score, reverse=True)
        return stories

    def print_story_summary(self, stories: list[RedditStory]) -> None:
        """Print a formatted summary of found stories."""
        print(f"\n{'='*60}")
        print(f"📖 Found {len(stories)} stories suitable for narration")
        print(f"{'='*60}\n")

        for i, story in enumerate(stories[:10], 1):
            duration = story.estimated_duration_minutes()
            update_tag = " ✅ HAS UPDATE" if story.has_update else ""
            print(f"{i}. [{story.subreddit}] {story.title[:60]}...")
            print(f"   Score: {story.score:,} | Words: {story.word_count} | ~{duration} min{update_tag}")
            print(f"   {story.url}\n")

    def save_stories(self, stories: list[RedditStory], filename: str = "stories.json") -> None:
        """Save stories to a JSON file for later use."""
        data = {
            "scraped_at": datetime.now().isoformat(),
            "total_found": len(stories),
            "stories": [s.to_dict() for s in stories],
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print(f"✅ Saved {len(stories)} stories to {filename}")

    def export_script_draft(self, story: RedditStory, filename: Optional[str] = None) -> str:
        """
        Export a story as a narration script draft.
        Formats the Reddit post text for AI voice narration.
        """
        if filename is None:
            safe_title = re.sub(r"[^a-zA-Z0-9]", "_", story.title[:40])
            filename = f"script_{safe_title}.txt"

        script = f"""PIXELNARRATOR — NARRATION SCRIPT DRAFT
======================================
Source: {story.url}
Subreddit: r/{story.subreddit}
Score: {story.score:,} upvotes
Word Count: {story.word_count} words
Est. Duration: {story.estimated_duration_minutes()} minutes

======================================
HOOK (use the most dramatic line from the story):
[PICK THE BEST LINE AND PUT IT HERE]

======================================
TITLE CARD:
"{story.title}"
Source: r/{story.subreddit}

======================================
NARRATION:

{story.text}

"""

        if story.has_update:
            script += f"""
======================================
UPDATE (read this after the main story):

{story.update_text}
"""

        if story.top_comments:
            script += """
======================================
TOP REDDIT COMMENTS (read 3-4 of these):

"""
            for comment in story.top_comments[:5]:
                script += f"• {comment}\n\n"

        script += """
======================================
OUTRO:
"What do you think? Let me know in the comments below.
Follow @PixelNarrator on TikTok and Instagram for more stories like this.
See you in the next one."
"""

        with open(filename, "w") as f:
            f.write(script)

        print(f"✅ Script draft saved to {filename}")
        return filename


# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    print("🎮 PixelNarrator — Reddit Story Scraper")
    print("=" * 40)

    scraper = RedditStoryScraper()

    print("\nFetching top stories from the past week...")
    stories = scraper.fetch_stories(time_filter="week", limit=25)

    scraper.print_story_summary(stories)
    scraper.save_stories(stories, "stories_this_week.json")

    if stories:
        print("\n📝 Exporting script draft for top story...")
        scraper.export_script_draft(stories[0], "top_story_script.txt")
        print("\nReview 'top_story_script.txt' and record narration with ElevenLabs or Murf.ai")


if __name__ == "__main__":
    main()
