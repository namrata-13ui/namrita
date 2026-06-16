import requests
from bs4 import BeautifulSoup
import json

url = "http://quotes.toscrape.com"

# Send request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all quotes
quote_blocks = soup.find_all("div", class_="quote")

all_quotes = []

print("Albert Einstein Quotes:")
print("-" * 30)

# Extract quotes and authors
for block in quote_blocks:
    quote = block.find("span", class_="text").text
    author = block.find("small", class_="author").text

    # Save all quotes
    all_quotes.append({
        "quote": quote,
        "author": author
    })

    # Print only Albert Einstein quotes
    if author == "Albert Einstein":
        print(quote)

# Save all quotes to JSON file
with open("quotes.json", "w") as file:
    json.dump(all_quotes, file, indent=4)

# Print total number of quotes scraped
print("\nTotal number of quotes scraped:", len(all_quotes))
