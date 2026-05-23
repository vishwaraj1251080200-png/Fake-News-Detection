import requests
import re

API_KEY = "PASTE_YOUR_NEWSAPI_KEY_HERE"

TRUSTED_SOURCES = [

    "BBC News",
    "CNN",
    "Reuters",
    "Associated Press",
    "The New York Times",
    "Washington Post",
    "The Guardian",
    "Al Jazeera English",
    "Bloomberg",
    "CNBC",
    "Fox News",
    "ABC News",
    "CBS News",
    "NBC News",
    "USA Today",
    "Financial Times",
    "Forbes",
    "Business Insider",
    "The Wall Street Journal",
    "Sky News",
    "News18",
    "NDTV",
    "India Today",
    "Times of India",
    "The Hindu",
    "Hindustan Times",
    "ANI News",
    "ABP News",
    "Zee News",
    "Republic World",
    "Firstpost",
    "Economic Times",
    "DNA India",
    "Deccan Herald",
    "The Indian Express",
    "Outlook India",
    "LiveMint",
    "Scroll.in",
    "The Quint",
    "News24",
    "Aaj Tak",
    "India TV",
    "CNN-News18",
    "WION",
    "NASA",
    "ISRO",
    "WHO",
    "UNESCO",
    "United Nations",
    "World Bank",
    "IMF",
    "European Space Agency",
    "National Geographic",
    "Discovery",
    "Science Daily",
    "Nature",
    "TechCrunch",
    "The Verge",
    "Wired",
    "Mashable",
    "Ars Technica",
    "CNET",
    "Engadget",
    "PCMag",
    "Gizmodo",
    "Reuters UK",
    "Reuters India",
    "AP News",
    "The Sun",
    "Daily Mail",
    "Independent",
    "Telegraph",
    "The Times",
    "NPR",
    "PBS News",
    "Axios",
    "Politico",
    "Vox",
    "Time",
    "People",
    "ESPN",
    "Sky Sports",
    "Sports Illustrated",
    "Cricbuzz",
    "ESPN Cricinfo",
    "Goal.com",
    "FIFA",
    "ICC",
    "BCCI",
    "UEFA",
    "Olympics",
    "CoinDesk",
    "CoinTelegraph",
    "Yahoo News",
    "Google News",
    "MSNBC",
    "Daily Beast",
    "Newsweek",
    "The Economist",
    "Vice News",
    "HuffPost",
    "Medium",
    "BuzzFeed News",
    "Los Angeles Times",
    "Chicago Tribune",
    "Boston Globe",
    "South China Morning Post",
    "Japan Times",
    "The Korea Times",
    "Channel News Asia",
    "Sydney Morning Herald",
    "Global News",
    "CBC News",
    "CTV News",
    "France24",
    "DW News",
    "Euronews",
    "RT News",
    "TASS",
    "Sputnik",
    "Anadolu Agency",
    "Arab News",
    "Jerusalem Post",
    "Haaretz",
    "Malay Mail",
    "Rappler",
    "Jakarta Post",
    "Bangkok Post",
    "Philippine Daily Inquirer",
    "The Nation Thailand",
    "New Zealand Herald",
    "Stuff.co.nz",
    "El Pais",
    "Le Monde",
    "Corriere della Sera",
    "La Repubblica",
    "Der Spiegel",
    "Bild",
    "Globo",
    "Folha de S.Paulo",
    "Clarín",
    "La Nación",
    "SABC News",
    "Daily Maverick",
    "Punch Nigeria",
    "Vanguard Nigeria",
    "Khaleej Times",
    "Gulf News",
    "The Peninsula Qatar",
    "Doha News",
    "Arabian Business",
    "Moneycontrol",
    "Investing.com",
    "MarketWatch",
    "Seeking Alpha",
    "Morningstar",
    "Barron's",
    "ThePrint",
    "OpenAI",
    "Google AI Blog",
    "Microsoft News",
    "Apple Newsroom",
    "Meta Newsroom"

]
def make_search_query(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9 ]", " ", text)

    words = text.split()

    stop_words = {
        "the", "is", "are", "was", "were", "a", "an", "and", "or",
        "to", "of", "in", "on", "for", "with", "by", "from", "this",
        "that", "have", "has", "had", "new"
    }

    keywords = [word for word in words if word not in stop_words]

    return " ".join(keywords[:8])

def verify_news(query):
    url = "https://newsapi.org/v2/everything"

    search_query = make_search_query(query)

    params = {
        "q": search_query,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 10,
        "apiKey": API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        articles = []

        if data.get("status") == "ok":
            for article in data.get("articles", []):
                source = article["source"]["name"]

                articles.append({
                    "source": source,
                    "title": article["title"],
                    "time": article["publishedAt"],
                    "url": article["url"],
                    "trusted": source in TRUSTED_SOURCES
                })

        return articles

    except Exception:
        return []