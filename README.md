# YouTube Trending Analytics

## Project Overview

This project analyzes YouTube Trending Video data using an end-to-end analytics workflow, including data extraction, transformation, storage in a MySQL data warehouse, and interactive visualization in Power BI.

The goal is to identify trending patterns, category performance, channel engagement, and video popularity through data-driven insights.

---

## Project Architecture

Raw CSV Data

↓

Python ETL Pipeline

↓

MySQL Data Warehouse

↓

Star Schema Modeling

↓

Power BI Dashboard

---

## Technologies Used

### Programming & Data Processing

* Python
* Pandas
* NumPy

### Database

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
* Pycharm
* MySQL Workbench

---

## Data Warehouse Design

### Fact Table

**fact_trending_snapshot**

Stores daily trending video metrics:

* Views
* Likes
* Comments
* Trending Date
* Engagement Metrics

### Dimension Tables

**dim_video**

* Video ID
* Title
* Publish Date

**dim_channel**

* Channel Information

**dim_category**

* Video Categories


---

## ETL Process

### Extract

* Load raw YouTube trending datasets

### Transform

* Data cleaning
* Missing value handling
* Data type conversion
* Feature preparation

### Load

* Load transformed data into MySQL
* Populate dimension tables
* Populate fact table

---

## Dashboard Features

### Overview Dashboard

* Total Views
* Total Likes
* Total Comments
* Total Videos

### Category Analysis

* Top Categories
* Category Performance Comparison

### Channel Analysis

* Top Performing Channels
* Channel Engagement Metrics

### Trending Analysis

* Trending Activity Over Time
* Daily and Monthly Performance Trends

---

## Key Skills Demonstrated

* Data Cleaning
* ETL Development
* SQL Querying
* Data Warehouse Modeling
* Star Schema Design
* Power BI Dashboard Development
* DAX Measures
* Business Intelligence Reporting

---

## Project Structure

youtube-trending-analytics

├── crawler/          # YouTube data collection

├── analysis/         # Exploratory Data Analysis (EDA)

├── data/             # Raw and processed datasets

├── etl/              # Data cleaning and warehouse loading

├── sql/              # Schema and analytical SQL queries

├── powerbi/          # Power BI dashboard file

├── screenshots/      # Dashboard screenshots

├── logs/             # ETL execution logs

├── utils/            # Helper functions

├── config.py

├── requirements.txt

└── README.md

---

## Dashboard Preview

### Overview Dashboard

(Add screenshot here)

### Category Analysis

(Add screenshot here)

### Data Model (Star Schema)

(Add screenshot here)

---

## Future Improvements

* Automated ETL scheduling
* Incremental data loading
* Advanced engagement analysis
* Trend prediction using machine learning

---

## Author

Data Analyst Portfolio Project
