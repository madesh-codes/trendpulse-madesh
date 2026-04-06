"""
TrendPulse - Task 1: Data Collection
Fetches trending stories from HackerNews API, categorises them by keyword,
and saves the results to a dated JSON file in the data/ folder.

Single-pass approach: each story is fetched only once and sorted into
its category — much faster than looping per category.
"""

import requests
import json
import os
import time
from datetime import datetime

# --- Configuration ---

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{id}.json"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

MAX_STORY_IDS = 500
MAX_PER_CATEGORY = 25

# Broad keyword lists to maximise matches across the 500 available stories
CATEGORIES = {
    "technology": [
        "ai", "software", "tech", "code", "computer", "data", "cloud", "api",
        "gpu", "llm", "programming", "developer", "open source", "model", "robot",
        "chip", "hardware", "security", "python", "javascript", "linux", "windows",
        "apple", "google", "microsoft", "github", "database", "browser", "app",
        "startup", "saas", "devops", "backend", "frontend", "framework", "rust",
        "golang", "typescript", "docker", "kubernetes", "aws", "azure", "gpt",
        "neural", "machine learning", "deep learning", "algorithm", "open-source",
    ],
    "worldnews": [
        "war", "government", "country", "president", "election", "climate",
        "attack", "global", "policy", "law", "minister", "conflict", "crisis",
        "military", "sanctions", "vote", "court", "senate", "congress", "treaty",
        "diplomacy", "trade", "inflation", "economy", "federal", "supreme",
        "protest", "refugee", "immigration", "border", "nuclear", "ukraine",
        "russia", "china", "europe", "middle east", "africa", "india", "iran",
        "israel", "parliament", "democracy", "authoritarian", "tariff", "trump",
        "biden", "geopolitics", "nato", "un ", "united nations",
    ],
    "sports": [
        "nfl", "nba", "fifa", "sport", "game", "team", "player", "league",
        "championship", "match", "coach", "season", "tournament", "win", "olympic",
        "cricket", "athletics", "football", "basketball", "baseball", "soccer",
        "tennis", "golf", "formula", "racing", "swimming", "boxing", "ufc",
        "transfer", "stadium", "referee", "goal", "score", "draft", "playoffs",
        "super bowl", "world cup", "grand slam", "marathon",
    ],
    "science": [
        "research", "study", "space", "physics", "biology", "discovery", "nasa",
        "genome", "health", "cancer", "brain", "energy", "scientists", "medicine",
        "vaccine", "planet", "climate", "ocean", "gene", "dna", "evolution",
        "quantum", "telescope", "asteroid", "mars", "moon", "experiment",
        "laboratory", "fossil", "species", "ecology", "virus", "bacteria",
        "psychology", "neuroscience", "chemistry", "atom", "particle",
        "renewable", "solar", "battery", "electric", "fusion",
    ],
    "entertainment": [
        "movie", "film", "music", "netflix", "game", "book", "show", "award",
        "streaming", "artist", "album", "concert", "cinema", "podcast", "tv",
        "series", "comedy", "drama", "actor", "director", "disney", "marvel",
        "hbo", "youtube", "spotify", "record", "release", "trailer", "review",
        "anime", "manga", "fiction", "novel", "theatre", "festival", "oscar",
        "grammy", "emmy", "billboard", "chart", "video game", "playstation",
        "xbox", "nintendo", "steam",
    ],
}


def assign_category(title):
    """Return the first matching category for a title, or None."""
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return None


def fetch_story(story_id):
    """Fetch a single story. Returns dict or None on failure."""
    url = ITEM_URL.format(id=story_id)
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"  Warning: Could not fetch story {story_id} — {e}")
        return None


def main():
    # Step 1: Get top story IDs
    print("Fetching top story IDs from HackerNews...")
    try:
        response = requests.get(TOP_STORIES_URL, headers=HEADERS, timeout=10)
        response.raise_for_status()
        story_ids = response.json()[:MAX_STORY_IDS]
    except requests.RequestException as e:
        print(f"Fatal: Could not fetch top stories — {e}")
        return

    print(f"Retrieved {len(story_ids)} story IDs. Starting collection...\n")

    # Step 2: Single pass — fetch each story once, sort into categories
    collected = {cat: [] for cat in CATEGORIES}

    for i, story_id in enumerate(story_ids):
        # Exit early if all categories are full
        if all(len(collected[cat]) >= MAX_PER_CATEGORY for cat in CATEGORIES):
            print(f"All categories full after {i} stories. Stopping early.")
            break

        story_data = fetch_story(story_id)
        if not story_data or "title" not in story_data:
            continue

        title = story_data.get("title", "")
        category = assign_category(title)

        # Skip if no match or that category is already full
        if category is None or len(collected[category]) >= MAX_PER_CATEGORY:
            continue

        # Build the entry with all 7 required fields
        entry = {
            "post_id":      story_data.get("id"),
            "title":        title,
            "category":     category,
            "score":        story_data.get("score", 0),
            "num_comments": story_data.get("descendants", 0),
            "author":       story_data.get("by", "unknown"),
            "collected_at": datetime.now().isoformat(),
        }
        collected[category].append(entry)

        # Show progress every 50 fetches
        if (i + 1) % 50 == 0:
            counts = {cat: len(collected[cat]) for cat in CATEGORIES}
            print(f"  [{i+1} fetched] {counts}")

        # Sleep 2 seconds every 100 fetches
        if (i + 1) % 100 == 0:
            time.sleep(2)

    # Print per-category summary
    print()
    for cat, stories in collected.items():
        print(f"  [{cat}] {len(stories)} stories collected.")

    # Step 3: Save to data/trends_YYYYMMDD.json
    all_stories = [s for stories in collected.values() for s in stories]

    os.makedirs("data", exist_ok=True)
    today = datetime.now().strftime("%Y%m%d")
    output_path = f"data/trends_{today}.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_stories, f, indent=2, ensure_ascii=False)

    print(f"\nCollected {len(all_stories)} stories. Saved to {output_path}")


if __name__ == "__main__":
    main()
