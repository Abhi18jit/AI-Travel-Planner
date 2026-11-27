from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(
    api_key = os.getenv("TAVILY_API_KEY")
)

def tavily_search(query):
    response = client.search(
        query=query,
        max_results=5
    )

#######################################################
    # O/P Format using TavilyClient.search() method
#     {
#     "query": "...",
#     "results": [
#         {
#             "title": "...",
#             "url": "...",
#             "content": "...",
#             "score": 0.95
#         }
#     ]
# }
#######################################################

    results = []

    #enumerate() is used when you need both the index and the value while looping through an iterable.
    for i, r in enumerate(response['results'], 1): 
        title = r.get("title", "Unknown")
        url = r.get("url", "")
        content = r.get("content", "").strip()

        if len(content) > 300:
            content = content[:300].rsplit(" ", 1)[0] + "..." #trim out the last leftout word 

        results.append(f"{i}. **{title}**\n {url}\n {content}")

    return "\n\n".join(results)