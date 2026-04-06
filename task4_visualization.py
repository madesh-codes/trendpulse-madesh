"""
TrendPulse - Task 4: Visualizations
Loads the analysed CSV from Task 3 and creates 3 charts using Matplotlib.
Also combines all 3 into a dashboard figure for the bonus marks.
All charts are saved as PNG files in the outputs/ folder.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# --- Step 1: Setup ---

# Load the analysed CSV produced by Task 3
df = pd.read_csv("data/trends_analysed.csv")
print(f"Loaded {len(df)} rows from data/trends_analysed.csv")

# Create the outputs/ folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)


# --- Chart 1: Top 10 Stories by Score (horizontal bar chart) ---

# Sort by score descending and take the top 10
top10 = df.sort_values("score", ascending=False).head(10).copy()

# Shorten titles longer than 50 characters so they fit on the y-axis
top10["short_title"] = top10["title"].apply(
    lambda t: t[:50] + "..." if len(t) > 50 else t
)

# Plot horizontal bar chart (invert y-axis so highest score is at the top)
fig1, ax1 = plt.subplots(figsize=(10, 6))
ax1.barh(top10["short_title"], top10["score"], color="steelblue")
ax1.invert_yaxis()  # highest score at the top
ax1.set_title("Top 10 Stories by Score", fontsize=14, fontweight="bold")
ax1.set_xlabel("Score (upvotes)")
ax1.set_ylabel("Story Title")
plt.tight_layout()

# Save before showing — required by the task
plt.savefig("outputs/chart1_top_stories.png", dpi=150)
plt.show()
print("Saved: outputs/chart1_top_stories.png")


# --- Chart 2: Stories per Category (bar chart with different colours) ---

# Count stories per category
category_counts = df["category"].value_counts()

# Use a distinct colour for each bar
colours = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2"]

fig2, ax2 = plt.subplots(figsize=(8, 5))
ax2.bar(category_counts.index, category_counts.values, color=colours)
ax2.set_title("Stories per Category", fontsize=14, fontweight="bold")
ax2.set_xlabel("Category")
ax2.set_ylabel("Number of Stories")
plt.tight_layout()

plt.savefig("outputs/chart2_categories.png", dpi=150)
plt.show()
print("Saved: outputs/chart2_categories.png")


# --- Chart 3: Score vs Comments (scatter plot, coloured by is_popular) ---

# Split into popular and non-popular stories for separate colours
popular     = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

fig3, ax3 = plt.subplots(figsize=(8, 5))

# Plot non-popular stories first (background layer)
ax3.scatter(not_popular["score"], not_popular["num_comments"],
            color="lightcoral", label="Not Popular", alpha=0.7)

# Plot popular stories on top
ax3.scatter(popular["score"], popular["num_comments"],
            color="steelblue", label="Popular", alpha=0.7)

ax3.set_title("Score vs Number of Comments", fontsize=14, fontweight="bold")
ax3.set_xlabel("Score (upvotes)")
ax3.set_ylabel("Number of Comments")
ax3.legend()
plt.tight_layout()

plt.savefig("outputs/chart3_scatter.png", dpi=150)
plt.show()
print("Saved: outputs/chart3_scatter.png")


# --- Bonus: Dashboard — all 3 charts in one figure ---

fig, axes = plt.subplots(1, 3, figsize=(20, 6))
fig.suptitle("TrendPulse Dashboard", fontsize=18, fontweight="bold")

# Panel 1: Top 10 horizontal bar
axes[0].barh(top10["short_title"], top10["score"], color="steelblue")
axes[0].invert_yaxis()
axes[0].set_title("Top 10 Stories by Score")
axes[0].set_xlabel("Score")

# Panel 2: Stories per category
axes[1].bar(category_counts.index, category_counts.values, color=colours)
axes[1].set_title("Stories per Category")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Count")

# Panel 3: Scatter plot
axes[2].scatter(not_popular["score"], not_popular["num_comments"],
                color="lightcoral", label="Not Popular", alpha=0.7)
axes[2].scatter(popular["score"], popular["num_comments"],
                color="steelblue", label="Popular", alpha=0.7)
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")
axes[2].legend()

plt.tight_layout()
plt.savefig("outputs/dashboard.png", dpi=150)
plt.show()
print("Saved: outputs/dashboard.png")

print("\nAll charts saved to outputs/ folder.")