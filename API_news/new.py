import os
import requests
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).with_name(".env"))

api_key = os.getenv("NEWS_API_KEY")
if not api_key:
    print("API key not found. Check your .env file and variable name.")
else:
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "country": "spain",
        "pageSize": 5,
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers={"X-Api-Key": api_key},
            timeout=10,
        )

        if response.status_code == 200:
            articles = response.json().get("articles", [])

            if not articles:
                print("No headlines found.")
            else:
                for number, article in enumerate(articles, start=1):
                    print(f"\n{number}. {article['title']}")
                    print(f"   Source: {article['source']['name']}")
                    print(f"   Link: {article['url']}")

        else:
            print(f"NewsAPI error {response.status_code}: {response.text}")

    except requests.exceptions.RequestException as error:
        print(f"Could not reach NewsAPI: {error}")