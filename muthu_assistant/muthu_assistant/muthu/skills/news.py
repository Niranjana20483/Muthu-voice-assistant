"""
news.py - Fetches top headlines using NewsAPI.
Falls back to a helpful message if no API key is configured.
"""

import requests
import logging

logger = logging.getLogger(__name__)

NEWS_URL = "https://newsapi.org/v2/top-headlines"


class NewsSkill:

    def __init__(self, api_key: str = "", country: str = "in", max_articles: int = 5):
        self.api_key = api_key.strip()
        self.country = country
        self.max_articles = max_articles

    def get_news(self) -> str:
        if not self.api_key or self.api_key == "YOUR_NEWSAPI_KEY":
            return (
                "I don't have a News API key configured. "
                "Please add your NewsAPI key in config.json to get the latest headlines."
            )

        try:
            params = {
                "country": self.country,
                "pageSize": self.max_articles,
                "apiKey": self.api_key,
            }
            response = requests.get(NEWS_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            articles = data.get("articles", [])
            if not articles:
                return "I couldn't find any news articles right now."

            headlines = [
                f"{i + 1}. {a['title'].split(' - ')[0].strip()}"
                for i, a in enumerate(articles)
                if a.get("title")
            ]

            if not headlines:
                return "No readable headlines available."

            intro = f"Here are the top {len(headlines)} headlines: "
            return intro + ". ".join(headlines) + "."

        except requests.exceptions.ConnectionError:
            return "No internet connection. I can't fetch the news right now."
        except requests.exceptions.HTTPError as e:
            logger.error(f"News HTTP error: {e}")
            return "I had trouble fetching the news. Please check your API key."
        except Exception as e:
            logger.error(f"News error: {e}")
            return "Something went wrong while fetching the news."
