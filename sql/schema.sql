-- =========================================
-- CREATE DATABASE
-- =========================================

CREATE DATABASE IF NOT EXISTS youtube_dw;

USE youtube_dw;


-- =========================================
-- DROP TABLES (OPTIONAL)
-- =========================================

DROP TABLE IF EXISTS fact_trending_snapshot;
DROP TABLE IF EXISTS dim_video;
DROP TABLE IF EXISTS dim_category;


-- =========================================
-- DIMENSION TABLE: CATEGORY
-- =========================================

CREATE TABLE dim_category (

    category_id INT PRIMARY KEY,

    category_name VARCHAR(100)

);


-- =========================================
-- DIMENSION TABLE: VIDEO
-- =========================================

CREATE TABLE dim_video (

    video_key INT AUTO_INCREMENT PRIMARY KEY,

    video_id VARCHAR(20) UNIQUE,

    title TEXT,

    channel_id VARCHAR(100),

    channel_title VARCHAR(255),

    category_id INT,

    published_at DATETIME,

    duration_seconds INT,

    duration_minutes FLOAT,

    FOREIGN KEY (category_id)
    REFERENCES dim_category(category_id)

);


-- =========================================
-- FACT TABLE: TRENDING SNAPSHOT
-- =========================================

CREATE TABLE fact_trending_snapshot (

    snapshot_id BIGINT AUTO_INCREMENT PRIMARY KEY,

    video_key INT,

    crawl_datetime DATETIME,

    trending_rank INT,

    view_count BIGINT,

    like_count BIGINT,

    comment_count BIGINT,

    engagement BIGINT,

    engagement_rate FLOAT,

    views_per_hour FLOAT,

    video_age_hours FLOAT,

    publish_hour INT,

    publish_dayofweek INT,

    is_weekend BOOLEAN,

    log_views FLOAT,

    log_engagement FLOAT,

    log_views_per_hour FLOAT,

    FOREIGN KEY (video_key)
    REFERENCES dim_video(video_key)

);


-- =========================================
-- INDEXES (IMPORTANT FOR ANALYTICS)
-- =========================================

CREATE INDEX idx_video_id
ON dim_video(video_id);


CREATE INDEX idx_channel_title
ON dim_video(channel_title(100));


CREATE INDEX idx_crawl_datetime
ON fact_trending_snapshot(crawl_datetime);


CREATE INDEX idx_trending_rank
ON fact_trending_snapshot(trending_rank);


CREATE INDEX idx_views
ON fact_trending_snapshot(view_count);


CREATE INDEX idx_views_per_hour
ON fact_trending_snapshot(views_per_hour);


-- =========================================
-- CHECK TABLES
-- =========================================

SHOW TABLES;