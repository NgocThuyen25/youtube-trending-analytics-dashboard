import pandas as pd
import glob
import numpy as np

print("===== START DATA CLEANING (ML READY - SAFE) =====")

# =========================================
# 1. LOAD DATA
# =========================================
files = glob.glob("data/raw/*.csv")
print(f"Found {len(files)} raw files")

df = pd.concat([
    pd.read_csv(
        f,
        dtype={
            "view_count": "Int64",
            "like_count": "Int64",
            "comment_count": "Int64",
            "trending_rank": "Int64"
        }
    )
    for f in files
], ignore_index=True)

print(f"Total rows (raw): {len(df)}")
# remove unnecessary csv index column
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# =========================================
# 2. DATETIME
# =========================================
df["published_at"] = pd.to_datetime(df["published_at"], utc=True, errors="coerce")
df["crawl_time"] = pd.to_datetime(df["crawl_time"], utc=True, errors="coerce")
df["crawl_date"] = df["crawl_time"].dt.date

print("After datetime:", len(df))


# =========================================
# 3. DROP NULL (CHỈ DROP CẦN THIẾT)
# =========================================
df = df.dropna(subset=["published_at", "crawl_time", "view_count"])

print("After drop essential null:", len(df))


# =========================================
# 4. DURATION → SECONDS
# =========================================
df["duration_seconds"] = pd.to_timedelta(df["duration"], errors="coerce").dt.total_seconds()

# fallback
df["duration_seconds"] = df["duration_seconds"].fillna(0)

df["duration_minutes"] = (df["duration_seconds"] / 60).round(2)


# =========================================
# 5. VIDEO AGE
# =========================================
df["video_age_hours"] = (
    (df["crawl_time"] - df["published_at"])
    .dt.total_seconds() / 3600
)

# lọc hợp lý (NHẸ hơn)
df = df[df["video_age_hours"] > 0]

print("After video age filter:", len(df))

# =========================================
# category_id -> int
# =========================================
df["category_id"] = (
    df["category_id"]
    .fillna(0)
    .astype(int)
)

# =========================================
# 6. BASIC FEATURES
# =========================================
df["like_count"] = df["like_count"].fillna(0)
df["comment_count"] = df["comment_count"].fillna(0)

df["engagement"] = df["like_count"] + df["comment_count"]

# tránh chia 0
df["engagement_rate"] = df["engagement"] / df["view_count"].replace(0, np.nan)

df["views_per_hour"] = df["view_count"] / df["video_age_hours"].replace(0, np.nan)


# =========================================
# 7. TIME FEATURES
# =========================================
df["publish_hour"] = df["published_at"].dt.hour
df["publish_dayofweek"] = df["published_at"].dt.dayofweek

df["is_weekend"] = df["publish_dayofweek"].isin([5, 6]).astype(int)


# =========================================
# 8. LOG TRANSFORM
# =========================================
df["log_views"] = np.log1p(df["view_count"])
df["log_engagement"] = np.log1p(df["engagement"])

# tránh log NaN
df["log_views_per_hour"] = np.log1p(df["views_per_hour"].fillna(0))


# =========================================
# 9. OUTLIER (SAFE VERSION)
# =========================================
def remove_outliers_safe(df, col):
    temp = df[col].dropna()

    if len(temp) < 10:
        return df  # không đủ data thì bỏ qua

    q1 = temp.quantile(0.25)
    q3 = temp.quantile(0.75)
    iqr = q3 - q1

    if iqr == 0:
        return df

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    return df[(df[col].isna()) | ((df[col] >= lower) & (df[col] <= upper))]

# df = remove_outliers_safe(df, "views_per_hour")

print("After outlier removal:", len(df))


# =========================================
# 10. FINAL CLEAN (KHÔNG DROP ALL)
# =========================================
df = df.dropna(subset=[
    "view_count",
    "video_age_hours",
    "views_per_hour"
])

df = df.drop_duplicates(subset=["video_id", "crawl_time"])

print("After final clean:", len(df))


# =========================================
# 11. SORT
# =========================================
df = df.sort_values(["crawl_time", "trending_rank"])


# =========================================
# 12. CHECK
# =========================================
print("\n===== NULL CHECK =====")
print(df.isnull().sum())

print("\n===== DESCRIBE =====")
print(df.describe())
print("\n===== DUPLICATE CHECK =====")

print(
    df.duplicated(
        subset=["video_id", "crawl_time"]
    ).sum()
)


# =========================================
# 13. SAVE
# =========================================
output_file = "data/processed/youtube_trending_transform.csv"

df.to_csv(output_file, index=False, encoding="utf-8-sig")

print(f"\nSaved → {output_file}")
print("===== CLEANING DONE =====")