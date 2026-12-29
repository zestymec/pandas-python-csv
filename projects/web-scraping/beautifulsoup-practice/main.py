from bs4 import BeautifulSoup
from pathlib import Path

website_path = Path(__file__).resolve().parent / "website.html"
with website_path.open("r", encoding="utf-8") as file:
    content = file.read()
    # print(content)

# soup = BeautifulSoup(content , lxml)
soup = BeautifulSoup(content , "html.parser")
# print(soup.title.string)
# print(soup.prettify)
# print(soup.a)

all_a = soup.find_all(name="h1 em")
# print(all_a.get("Text"))

# for tag in all_a:
#     # print(tag.getText())
#     print(tag.get("href"))



print(soup.find_all("a"))