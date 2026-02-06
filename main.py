import requests

query = input("What do you want to know today?: ")
api = "6266e11f0ad94e1b9b99228d51957bad"

url = f"https://newsapi.org/v2/everything?q={query}&from=2025-12-06&sortBy=publishedAt&apiKey={api}"

print(url)

content = requests.get(url).json()

for index, article in enumerate(content["articles"]):
    print(f"{index + 1}. {article["title"]} {article["url"]}")
    print("\n***************************************************\n")


'''
# ============================================================================
# NEWS ARTICLE FETCHER USING NEWS API
# ============================================================================
# This script fetches and displays recent news articles based on a user's query
# Uses the NewsAPI.org service to retrieve articles from various news sources
# ============================================================================

import requests  # Import requests library for making HTTP API calls
                 # Used to send GET requests to the News API and retrieve JSON data

# ============================================================================
# STEP 1: GET USER INPUT
# ============================================================================
# Prompt user to enter a topic/keyword they want to search for
# Examples: "python", "artificial intelligence", "climate change", "sports"
# The input is stored as a string in the 'query' variable
query = input("What do you want to know today?: ")

# ============================================================================
# STEP 2: SET UP API CREDENTIALS
# ============================================================================
# Your unique API key from NewsAPI.org
# This key authenticates your requests to the News API service
# 
# SECURITY WARNING: Never hardcode API keys in production code!
# Better practice: Use environment variables or config files
# Example: api = os.getenv('NEWS_API_KEY')
#
# To get your own API key:
# 1. Visit https://newsapi.org/
# 2. Sign up for a free account
# 3. Copy your API key from the dashboard
api = "6266e11f0ad94e1b9b99228d51957bad"

# ============================================================================
# STEP 3: CONSTRUCT THE API REQUEST URL
# ============================================================================
# Build the complete URL for the News API request using an f-string
# 
# URL breakdown:
# https://newsapi.org/v2/everything  ← Base endpoint for searching all articles
# ?q={query}                         ← Search query parameter (user's input)
# &from=2025-12-06                   ← Start date for articles (YYYY-MM-DD format)
# &sortBy=publishedAt                ← Sort results by publication date (newest first)
# &apiKey={api}                      ← Your authentication key
#
# Example final URL:
# https://newsapi.org/v2/everything?q=python&from=2025-12-06&sortBy=publishedAt&apiKey=6266e11f...
#
# Query parameters explained:
# - q: Search keywords (e.g., "bitcoin", "technology")
# - from: Articles published on or after this date
# - sortBy: Options are "publishedAt", "relevancy", "popularity"
# - apiKey: Required for authentication
url = f"https://newsapi.org/v2/everything?q={query}&from=2025-12-06&sortBy=publishedAt&apiKey={api}"

# Display the constructed URL in console for debugging/verification
# Helps you see exactly what URL is being requested
print(url)

# ============================================================================
# STEP 4: MAKE API REQUEST AND PARSE JSON RESPONSE
# ============================================================================
# requests.get(url) sends an HTTP GET request to the News API
# Returns a Response object containing the server's response
#
# .json() parses the JSON response data into a Python dictionary
# 
# The response structure looks like:
# {
#   "status": "ok",
#   "totalResults": 100,
#   "articles": [
#     {
#       "source": {"id": null, "name": "TechCrunch"},
#       "author": "John Doe",
#       "title": "Breaking: New AI Development",
#       "description": "Article summary...",
#       "url": "https://techcrunch.com/article1",
#       "publishedAt": "2025-12-06T10:30:00Z",
#       "content": "Full article content..."
#     },
#     { ... more articles ... }
#   ]
# }
#
# All this data is stored in the 'content' variable as a Python dictionary
content = requests.get(url).json()

# ============================================================================
# STEP 5: LOOP THROUGH AND DISPLAY ARTICLES
# ============================================================================
# enumerate() provides both the index and the article data while looping
# Syntax: enumerate(iterable, start=0)
#
# content["articles"] accesses the "articles" key in the dictionary
# This is a list of article objects (dictionaries)
#
# Loop iteration example:
# index=0, article={"title": "Article 1", "url": "http://...", ...}
# index=1, article={"title": "Article 2", "url": "http://...", ...}
# index=2, article={"title": "Article 3", "url": "http://...", ...}
for index, article in enumerate(content["articles"]):
    # ------------------------------------------------------------------------
    # Display article number, title, and URL
    # ------------------------------------------------------------------------
    # f-string formatting to create a numbered list
    # 
    # Components:
    # {index + 1} → Article number (1, 2, 3... instead of 0, 1, 2...)
    # {article["title"]} → Accesses the "title" field from article dictionary
    # {article["url"]} → Accesses the "url" field (link to full article)
    #
    # Example output:
    # 1. New Python 3.13 Released https://python.org/news/3.13
    print(f"{index + 1}. {article['title']} {article['url']}")
    
    # ------------------------------------------------------------------------
    # Print separator line for readability
    # ------------------------------------------------------------------------
    # \n → Newline character (moves to next line)
    # *** → Visual separator (51 asterisks)
    # 
    # Creates visual spacing between articles:
    # 
    # ***************************************************
    # 
    # Makes the output easier to read when displaying multiple articles
    print("\n***************************************************\n")

# ============================================================================
# EXAMPLE OUTPUT:
# ============================================================================
# What do you want to know today?: artificial intelligence
# https://newsapi.org/v2/everything?q=artificial intelligence&from=2025-12-06&sortBy=publishedAt&apiKey=6266e11f...
# 
# 1. OpenAI Releases GPT-5 https://techcrunch.com/openai-gpt5
# 
# ***************************************************
# 
# 2. AI Regulation Advances in Europe https://reuters.com/ai-regulation
# 
# ***************************************************
# 
# 3. Machine Learning Breakthrough at MIT https://mit.edu/ml-news
# 
# ***************************************************
# ============================================================================

# ============================================================================
# ADDITIONAL ARTICLE FIELDS YOU CAN ACCESS:
# ============================================================================
# article["source"]["name"]  → News source (e.g., "TechCrunch", "BBC News")
# article["author"]          → Article author name
# article["description"]     → Short summary/description
# article["publishedAt"]     → Publication timestamp
# article["content"]         → Article content snippet
# article["urlToImage"]      → URL of article's featured image
# ============================================================================
'''