import pandas as pd
from sqlalchemy import create_engine

print("===== LOAD FACT START =====")

# =========================================
# CONNECT MYSQL
# =========================================

engine = create_engine(
    mysql+pymysql://username:password@localhost/youtube_dw
)

# =========================================
# LOAD TRANSFORMED DATA
# =========================================

df = pd.read_csv(
    "data/processed/youtube_trending_transform.csv"
)

print("Data loaded:", len(df))

# =========================================
# LOAD DIM_VIDEO
# =========================================

dim_video = pd.read_sql(
    """
    SELECT
        video_key,
        video_id
    FROM dim_video
    """,
    con=engine
)

print("\n===== DIM VIDEO =====")
print(dim_video.head())

# =========================================
# MAP video_key
# =========================================

df = df.merge(
    dim_video,
    on="video_id",
    how="left"
)

# =========================================
# VALIDATE NULL KEYS
# =========================================

print("\n===== NULL CHECK =====")

missing_video_keys = df["video_key"].isnull().sum()

print("Missing video_key:", missing_video_keys)

if missing_video_keys > 0:
    print("\nERROR: Some video_key values are missing!")
    print("Check dim_video loading.")
    exit()

# =========================================
# BUILD FACT DATAFRAME
# =========================================

fact_df = df[
    [
        "video_key",
        "crawl_date",
        "trending_rank",
        "view_count",
        "like_count",
        "comment_count",
        "engagement",
        "engagement_rate",
        "views_per_hour",
        "video_age_hours",
        "publish_hour",
        "publish_dayofweek",
        "is_weekend",
        "log_views",
        "log_engagement",
        "log_views_per_hour"
    ]
].copy()

# =========================================
# RENAME COLUMNS
# =========================================

fact_df.rename(
    columns={
        "crawl_date": "crawl_datetime"
    },
    inplace=True
)

# =========================================
# DATETIME CONVERSION
# =========================================

fact_df["crawl_datetime"] = pd.to_datetime(
    fact_df["crawl_datetime"],
    errors="coerce"
)

# =========================================
# DATA TYPE FIXES
# =========================================

fact_df["video_key"] = fact_df["video_key"].astype(int)

fact_df["trending_rank"] = (
    fact_df["trending_rank"]
    .fillna(0)
    .astype(int)
)

fact_df["view_count"] = (
    fact_df["view_count"]
    .fillna(0)
    .astype(int)
)

fact_df["like_count"] = (
    fact_df["like_count"]
    .fillna(0)
    .astype(int)
)

fact_df["comment_count"] = (
    fact_df["comment_count"]
    .fillna(0)
    .astype(int)
)

fact_df["engagement"] = (
    fact_df["engagement"]
    .fillna(0)
    .astype(int)
)

fact_df["is_weekend"] = (
    fact_df["is_weekend"]
    .fillna(0)
    .astype(int)
)

# =========================================
# CHECK FACT DATAFRAME
# =========================================

print("\n===== FACT COLUMNS =====")
print(fact_df.columns)

print("\n===== FACT DTYPES =====")
print(fact_df.dtypes)

print("\n===== FACT DATAFRAME =====")
print(fact_df.head())

print("\nFact rows:", len(fact_df))

# =========================================
# LOAD FACT TABLE
# =========================================

fact_df.to_sql(
    "fact_trending_snapshot",
    con=engine,
    if_exists="append",
    index=False,
    method="multi",
    chunksize=1000
)

# =========================================
# VALIDATE FACT TABLE
# =========================================

fact_count = pd.read_sql(
    """
    SELECT COUNT(*) AS total_rows
    FROM fact_trending_snapshot
    """,
    con=engine
)

print("\n===== FACT TABLE COUNT =====")
print(fact_count)

print("\n===== LOAD FACT DONE =====")