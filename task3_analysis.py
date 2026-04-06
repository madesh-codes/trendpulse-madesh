"""
TrendPulse - Task 3: Analysis with Pandas & NumPy
Loads the cleaned CSV from Task 2, explores the data,
computes statistics using NumPy, adds new columns, and saves the result.
"""

import pandas as pd
import numpy as np

# --- Step 1: Load and Explore ---

# Load the cleaned CSV produced by Task 2
df = pd.read_csv("data/trends_clean.csv")

# Print the shape (rows, columns)
print(f"Loaded data: {df.shape}")

# Print the first 5 rows to see what we're working with
print("\nFirst 5 rows:")
print(df[["post_id", "title", "category", "score", "num_comments"]].head())

# Print average score and average num_comments across all stories
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()
print(f"\nAverage score   : {avg_score:.3f}")
print(f"Average comments: {avg_comments:.3f}")


# --- Step 2: Basic Analysis with NumPy ---

# Convert score column to a NumPy array for statistical calculations
scores = np.array(df["score"])

# Mean, median, and standard deviation of score
mean_score   = np.mean(scores)
median_score = np.median(scores)
std_score    = np.std(scores)

# Highest and lowest score
max_score = np.max(scores)
min_score = np.min(scores)

print("\n--- NumPy Stats ---")
print(f"Mean score   : {mean_score:.3f}")
print(f"Median score : {median_score:.3f}")
print(f"Std deviation: {std_score:.3f}")
print(f"Max score    : {max_score}")
print(f"Min score    : {min_score}")

# Which category has the most stories?
top_category = df["category"].value_counts().idxmax()
top_count    = df["category"].value_counts().max()
print(f"\nMost stories in: {top_category} ({top_count} stories)")

# Which story has the most comments?
most_commented = df.loc[df["num_comments"].idxmax()]
print(f"\nMost commented story: \"{most_commented['title']}\" — {most_commented['num_comments']} comments")


# --- Step 3: Add New Columns ---

# engagement = num_comments / (score + 1)
# Measures how much discussion a story gets relative to its upvotes
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = True if score is above the average score, else False
# Uses the average score we already calculated above
df["is_popular"] = df["score"] > avg_score

print(f"\nNew columns added: 'engagement' and 'is_popular'")
print(f"Popular stories (above average score): {df['is_popular'].sum()}")


# --- Step 4: Save the Result ---

output_path = "data/trends_analysed.csv"
df.to_csv(output_path, index=False)

print(f"\nSaved to {output_path}")