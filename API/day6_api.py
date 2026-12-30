import requests
from bs4 import BeautifulSoup

response = requests.get("https://books.toscrape.com/")
soup = BeautifulSoup(response.text, "html.parser")

# Find all book articles on the page
books = soup.find_all("article", class_="product_pod")
print(f"Found {len(books)} books on this page")

# Get the title and price of each book
for book in books[:5]:  # first 5 only
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text
    print(f"{title}: {price}")