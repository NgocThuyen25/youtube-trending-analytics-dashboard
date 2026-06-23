import requests
import csv
import os
from datetime import datetime, timezone
from config import *
from utils.logger import log


BASE_URL = "https://www.googleapis.com/youtube/v3/videos"

os.makedirs(RAW_DATA_FOLDER, exist_ok=True)


def get_today_filename():
    today = datetime.now().strftime("%Y_%m_%d")
    return f"{RAW_DATA_FOLDER}/trending_{today}.csv"


def already_crawled_today():
    return os.path.exists(get_today_filename())


# ✅ thêm safe_int để tránh crash
def safe_int(x):
    try:
        return int(x)
    except:
        return 0


def get_trending_videos():

    videos = []
    page_token = None
    rank = 1

    # ✅ tạo timestamp 1 lần (tránh lệch thời gian)
    now = datetime.now(timezone.utc)

    while len(videos) < TOTAL_VIDEOS:

        params = {
            "part": "snippet,statistics,contentDetails",
            "chart": "mostPopular",
            "regionCode": REGION_CODE,
            "maxResults": MAX_RESULTS_PER_PAGE,
            "key": API_KEY
        }

        if page_token:
            params["pageToken"] = page_token

        response = requests.get(BASE_URL, params=params)

        if response.status_code != 200:
            log(f"API error: {response.status_code}")
            return []

        data = response.json()

        items = data.get("items", [])

        for item in items:

            stats = item.get("statistics", {})
            snippet = item.get("snippet", {})
            content = item.get("contentDetails", {})

            video = {
                # ✅ giữ cả date + time
                "crawl_date": now.strftime("%Y-%m-%d"),
                "crawl_time": now.isoformat(),

                "trending_rank": rank,
                "video_id": item["id"],

                "title": snippet.get("title"),
                "channel_id": snippet.get("channelId"),
                "channel_title": snippet.get("channelTitle"),
                "category_id": snippet.get("categoryId"),

                "published_at": snippet.get("publishedAt"),
                "duration": content.get("duration"),

                # ✅ safe convert
                "view_count": safe_int(stats.get("viewCount")),
                "like_count": safe_int(stats.get("likeCount")),
                "comment_count": safe_int(stats.get("commentCount"))
            }

            videos.append(video)

            rank += 1

            if len(videos) >= TOTAL_VIDEOS:
                break

        page_token = data.get("nextPageToken")

        if not page_token:
            break

    return videos


def save_to_csv(videos):

    filename = get_today_filename()

    fieldnames = [
        "crawl_date",
        "crawl_time",
        "trending_rank",
        "video_id",
        "title",
        "channel_id",
        "channel_title",
        "category_id",
        "published_at",
        "duration",
        "view_count",
        "like_count",
        "comment_count"
    ]

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:

        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()

        for v in videos:
            writer.writerow(v)

    return filename


def main():

    log("===== START CRAWLER =====")

    if already_crawled_today():
        log("Today already crawled. Skipping...")
        return

    log("Fetching trending videos...")

    videos = get_trending_videos()

    if not videos:
        log("No data fetched.")
        return

    file_saved = save_to_csv(videos)

    log(f"Crawled {len(videos)} videos")

    log(f"Saved file → {file_saved}")

    log("===== CRAWLER FINISHED =====")


if __name__ == "__main__":
    main()