import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ===== STYLE (QUAN TRỌNG) =====
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# ===== LOAD DATA =====
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(BASE_DIR, "data", "processed", "youtube_trending_clean_ml.csv")

df = pd.read_csv(file_path)

print("===== DATA INFO =====")
print(df.info())

print("\n===== DESCRIBE =====")
print(df.describe())

print("\n===== NULL VALUES =====")
print(df.isnull().sum())

# ===== MAP CATEGORY =====
category_map = {
    1: "Film & Animation",
    10: "Music",
    17: "Sports",
    19: "Travel & Events",
    20: "Gaming",
    22: "People & Blogs",
    24: "Entertainment"
}

df["category_name"] = df["category_id"].map(category_map)

# ===== DISTRIBUTION =====
plt.figure()
df["view_count"].hist(bins=50)
plt.title("Distribution of View Count")
plt.xlabel("View Count")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

plt.figure()
df["engagement_rate"].hist(bins=50)
plt.title("Distribution of Engagement Rate")
plt.xlabel("Engagement Rate")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# ===== LOG DISTRIBUTION (RẤT NÊN CÓ) =====
plt.figure()
df["log_views"].hist(bins=50)
plt.title("Log Distribution of View Count")
plt.xlabel("Log(View Count)")
plt.tight_layout()
plt.show()

# ===== CORRELATION =====
plt.figure(figsize=(12,10))
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Matrix")
plt.tight_layout()
plt.show()

# ===== SCATTER (CÓ ALPHA CHO DỄ NHÌN) =====
plt.figure()
sns.scatterplot(x="views_per_hour", y="trending_rank", data=df, alpha=0.5)
plt.title("Views per Hour vs Trending Rank")
plt.xlabel("Views per Hour")
plt.ylabel("Trending Rank")
plt.tight_layout()
plt.show()

plt.figure()
sns.scatterplot(x="engagement_rate", y="trending_rank", data=df, alpha=0.5)
plt.title("Engagement Rate vs Trending Rank")
plt.xlabel("Engagement Rate")
plt.ylabel("Trending Rank")
plt.tight_layout()
plt.show()

# ===== PUBLISH TIME =====
plt.figure(figsize=(12,6))
sns.boxplot(x="publish_hour", y="views_per_hour", data=df)
plt.title("Publish Hour vs Views per Hour")
plt.xlabel("Publish Hour")
plt.ylabel("Views per Hour")
plt.tight_layout()
plt.show()

plt.figure()
sns.boxplot(x="is_weekend", y="views_per_hour", data=df)
plt.title("Weekend vs Views per Hour")
plt.xlabel("Is Weekend")
plt.ylabel("Views per Hour")
plt.tight_layout()
plt.show()

# ===== CATEGORY ANALYSIS =====
cat = df.groupby("category_name").agg({
    "views_per_hour": "mean",
    "video_id": "count"
}).sort_values(by="views_per_hour", ascending=False)

print("\n===== CATEGORY ANALYSIS =====")
print(cat)

plt.figure(figsize=(10,6))
sns.barplot(x=cat.index, y=cat["views_per_hour"])
plt.title("Views per Hour by Category")
plt.xlabel("Category")
plt.ylabel("Views per Hour")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ===== TOP VIDEOS =====
top = df.sort_values("trending_rank").head(10)

print("\n===== TOP 10 VIDEOS =====")
print(top[["title", "view_count", "engagement_rate", "views_per_hour"]])