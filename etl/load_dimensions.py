import pandas as pd
from sqlalchemy import create_engine

print("===== LOAD DIMENSIONS START =====")

# =========================================
# CONNECT MYSQL (SQLAlchemy 1.4 compatible)
# =========================================
engine = create_engine(
    mysql+pymysql://username:password@localhost/youtube_dw
)

# =========================================
# LOAD DATA
# =========================================
df = pd.read_csv("data/processed/youtube_trending_transform.csv")

print("Data loaded:", len(df))

# =========================================
# DIM CATEGORY
# =========================================
dim_category = (
    df[["category_id"]]
    .drop_duplicates()
    .sort_values("category_id")
)

category_map = {
    1: "Film & Animation",
    10: "Music",
    17: "Sports",
    19: "Travel & Events",
    20: "Gaming",
    22: "People & Blogs",
    24: "Entertainment"
}

dim_category = (
    df[["category_id"]]
    .drop_duplicates()
    .sort_values("category_id")
)

dim_category["category_name"] = (
    dim_category["category_id"]
    .map(category_map)
)

print("\n===== DIM CATEGORY =====")
print(dim_category.head())

# INSERT dim_category
dim_category.to_sql(
    "dim_category",
    con=engine,
    if_exists="append",
    index=False,
    method="multi",
    chunksize=1000
)

print("dim_category loaded")

# =========================================
# DIM VIDEO
# =========================================
dim_video = df[
    [
        "video_id",
        "title",
        "channel_id",
        "channel_title",
        "category_id",
        "published_at",
        "duration_seconds",
        "duration_minutes"
    ]
].drop_duplicates(subset=["video_id"])

print("\n===== DIM VIDEO =====")
print(dim_video.head())

# INSERT dim_video
dim_video.to_sql(
    "dim_video",
    con=engine,
    if_exists="append",
    index=False,
    method="multi",
    chunksize=1000
)

print("dim_video loaded")

print("\n===== LOAD DIMENSIONS DONE =====")