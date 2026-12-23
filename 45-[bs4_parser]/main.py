from bs4 import BeautifulSoup
import requests

webpage = requests.get("https://news.ycombinator.com/news").text

soup = BeautifulSoup(webpage, "html.parser")

articles = soup.select(selector="td.title span.titleline a[href]")

articles = [articles[article] for article in range(len(articles)) if article % 2 == 0]


texts = []
href = []

for article in articles:
    texts.append(article.getText())
    href.append(article.get("href"))

upvotes = [int(points.getText().split()[0]) for points in soup.select(selector="span.subline span.score")]

print(texts)
print(href)
print(upvotes)

print("\n\n")

highest_upvotes_index = upvotes.index(max(upvotes))
print(highest_upvotes_index)
print(texts[highest_upvotes_index + 1])
print(href[highest_upvotes_index + 1])
print(upvotes[highest_upvotes_index])