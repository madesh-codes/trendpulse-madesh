"""
TrendPulse - Task 2: Data Processing
Loads the JSON file from Task 1, cleans it up using Pandas,
and saves the result as a tidy CSV file.
"""

import pandas as pd
import glob
import os

# --- Step 1: Load the JSON file from the data/ folder ---

# Find the trends JSON file automatically (handles any date in the filename)
json_files = glob.glob("data/trends_*.json")

if not json_files:
    print("Error: No trends JSON file found in data/ folder. Run task1 first.")
    exit()

# Pick the most recent file if there are multiple
json_path = sorted(json_files)[-1]

# Load JSON into a Pandas DataFrame
df = pd.read_json(json_path)

# Print how many rows were loaded
print(f"Loaded {len(df)} stories from {json_path}")


# --- Step 2: Clean the Data ---

# 2a: Remove duplicate rows based on post_id
# (same story might have been collected twice)
before = len(df)
df = df.drop_duplicates(subset="post_id")
print(f"\nAfter removing duplicates: {len(df)}")

# 2b: Drop rows where post_id, title, or score is missing
# (these are essential fields — a story without them is unusable)
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# 2c: Make sure score and num_comments are integers
# (they may have been stored as floats after JSON parsing)
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].fillna(0).astype(int)

# 2d: Remove low-quality stories where score is less than 5
# (very low scores indicate spam or irrelevant content)
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# 2e: Strip extra whitespace from the title column
# (titles sometimes have leading/trailing spaces)
df["title"] = df["title"].str.strip()

# Print final row count after all cleaning steps
print(f"\nRows remaining after cleaning: {len(df)}")


# --- Step 3: Save as CSV ---

# Save the cleaned DataFrame to data/trends_clean.csv
output_path = "data/trends_clean.csv"
df.to_csv(output_path, index=False)

# Confirmation message with row count
print(f"\nSaved {len(df)} rows to {output_path}")

# Print a summary of how many stories per category
print("\nStories per category:")
category_counts = df["category"].value_counts()
for category, count in category_counts.items():
    print(f"  {category:<15} {count}")