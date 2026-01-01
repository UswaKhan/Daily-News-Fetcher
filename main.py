""" Use the news API and the requests module to fetch the daily news related to differnt topics. 
Go to: http://newsapi.org/ and explore the various options to build your application. """

import requests

API_KEY = "YOUR_NEWSAPI_API_KEY"  # Replace with your NewsAPI key

def get_news(topic):
    """Fetches top news headlines based on the topic."""
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": topic,         # Topic to search
        "language": "en",   # News language
        "sortBy": "publishedAt",  # Sort by recent
        "apiKey": API_KEY
    }
    
    response = requests.get(url, params=params)
    
    # Check if API request is successful
    if response.status_code == 200:
        articles = response.json().get("articles")
        if articles:
            print(f"\n📰 News on: {topic.capitalize()}")
            print("-" * 50)
            for i, article in enumerate(articles[:5], start=1):  # Limit to first 5
                print(f"{i}. {article['title']}")
                print(f"   Source: {article['source']['name']}")
                print(f"   URL: {article['url']}\n")
        else:
            print("No articles found for this topic.")
    else:
        print("Error:", response.status_code)

# -------- MAIN PROGRAM --------
if __name__ == "__main__":
    topics = ["technology", "sports", "health", "business", "entertainment"]
    
    for topic in topics:
        get_news(topic)
