
import requests

def internet_search(query):
    try:
        response = requests.get(
            "https://api.duckduckgo.com/",
            params={
                "q": query,
                "format": "json",
                "no_html": 1,
                "skip_disambig": 1
            },
            timeout=5
        )

        response.raise_for_status()
        data = response.json()

        if data.get("AbstractText"):
            return data["AbstractText"]

        if data.get("Answer"):
            return data["Answer"]

        topics = data.get("RelatedTopics", [])

        for item in topics:
            if isinstance(item, dict) and item.get("Text"):
                return item["Text"]

        return "No results found."

    except requests.exceptions.Timeout:
        return "Internet timeout."

    except Exception as e:
        return f"Search error: {e}"
