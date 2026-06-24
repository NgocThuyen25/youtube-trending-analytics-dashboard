# YouTube Trending Analytics

## Project Overview

This project analyzes YouTube Trending Video data in Vietnam using an end-to-end analytics workflow, from data collection and ETL processing to data warehousing, SQL analytics, and interactive Power BI dashboards.

The objective is to uncover trending patterns, category performance, publishing-time impact, engagement behavior, and key factors influencing video popularity through data-driven insights.

---

## Project Architecture

YouTube Trending Data Collection

↓

Python ETL Pipeline

↓

MySQL Data Warehouse

↓

SQL Analytics

↓

Power BI Dashboard

---

## Technologies Used

### Programming & Data Processing

* Python
* Pandas
* NumPy

### Database & Analytics

* MySQL
* SQL

### Data Warehouse

* Star Schema Design

### Data Visualization

* Power BI
* DAX
* Power Query

### Tools

* Git
* GitHub
* PyCharm
* MySQL Workbench

---

## Data Warehouse Design

### Fact Table

**fact_trending_snapshot**

Stores daily trending video metrics:

* Trending Rank
* View Count
* Like Count
* Comment Count
* Engagement
* Engagement Rate
* Views Per Hour
* Video Age Hours
* Publish Hour

### Dimension Tables

**dim_video**

* Video ID
* Video Title
* Channel Information
* Publish Date
* Duration

**dim_category**

* Category ID
* Category Name

---

## ETL Process

### Extract

* Crawl YouTube Trending Video data
* Collect video metadata and performance metrics

### Transform

* Data cleaning
* Missing value handling
* Datetime conversion
* Duplicate removal
* Feature engineering
* Validation checks

### Load

* Load dimension tables
* Load fact table
* Populate MySQL Data Warehouse

---

## SQL Analytics

Performed analytical SQL queries including:

* JOIN operations
* Aggregations and GROUP BY
* Ranking functions
* Window functions
* Category analysis
* Trending analysis
* KPI calculations

---

## Dashboard Features

### Overview Dashboard

* Total Views
* Total Likes
* Total Comments
* Total Videos
* Trending Activity

### Category Analysis

* Top Categories
* Category Performance Comparison
* Average Views by Category

### Time Analysis

* Publishing Hour Analysis
* Weekend vs Weekday Analysis
* Trending Activity Over Time

### Engagement Analysis

* Engagement Distribution
* Views vs Engagement Analysis
* Engagement Performance Comparison

### Top Videos Analysis

* Top Trending Videos
* Top Performing Channels
* Ranking Analysis

### Executive Summary

* Key Findings
* Business Insights
* Recommendations

---

## Key Insights

* Views Per Hour remains a critical indicator of early trending performance.
* Film & Animation and Music categories generated the highest average views.
* Publishing videos around 4 PM significantly maximizes initial visibility and performance.
* A high engagement rate alone does not guarantee trending success, as view volume plays a larger role.
* Trending videos often achieve rapid view growth shortly after publishing, particularly during the late afternoon.

---

## Key Skills Demonstrated

* Data Collection & Crawling
* Data Cleaning
* ETL Development
* Feature Engineering
* SQL Analytics
* Data Warehouse Modeling
* Star Schema Design
* Power BI Dashboard Development
* DAX Measures
* Business Intelligence Reporting
* Data Storytelling

---

## Project Structure

```text
youtube-trending-analytics/

├── crawler/
├── analysis/
├── data/
├── etl/
├── sql/
├── powerbi/
├── screenshots/
├── logs/
├── utils/
│
├── config.py
├── requirements.txt
└── README.md
```

---

## Dashboard Preview

### Overview Dashboard

![Overview Dashboard](screenshots/Overview.png)

### Category Analysis

![Category Analysis](screenshots/Categories.png)

### Time Analysis

![Time Analysis](screenshots/Time%20Analysis.png)

### Engagement Analysis

![Engagement Analysis](screenshots/Engagement.png)

### Top Videos Analysis

![Top Videos Analysis](screenshots/Top%20Videos.png)

### Executive Summary & Insights

![Insights Dashboard](screenshots/Insights.png)


## Data Model (Star Schema)

![Star Schema](screenshots/star_schema.png)



```
```
