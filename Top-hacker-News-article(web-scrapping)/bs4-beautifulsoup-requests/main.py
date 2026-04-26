# from bs4 import BeautifulSoup

# with open("website.html") as file:
#     html_file = file.read()
#
# soup = BeautifulSoup(html_file, 'html.parser')
# parsed_html = soup.prettify()
#
# print(soup.title)
# print(soup.title.text)
# print(soup.p)

# all_anchors = soup.find_all(name ='a')
# print(all_anchors)


# for tag in all_anchors:
    # print(tag.get('href'))
    # print(tag.get('href'))

# heading = soup.find(name ='h1', id= "name")
# print(heading)
# section_heading = soup.find(name ='h3', class_ = "heading")
# print(section_heading.getText())
# print(section_heading.name)
# print(section_heading.get("class"))

# company_url = soup.select_one(selector= "p a")
# print(company_url)
#
# company_url = soup.select_one(selector= "#name")
# print(company_url)
#
# company_url = soup.select(selector= ".heading")
# print(company_url)


# ''' ToDo: Web scraping from a Live Url '''

from bs4 import BeautifulSoup
import requests

URL = "https://news.ycombinator.com/"

def get_top_article():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, 'html.parser')

    articles = soup.select(".titleline > a")
    subtexts = soup.select(".subtext")

    article_texts = []
    article_links = []
    article_upvotes = []

    for i in range(len(articles)):
        article_texts.append(articles[i].getText())
        article_links.append(articles[i].get("href"))

        score = subtexts[i].select_one(".score")
        if score:
            article_upvotes.append(int(score.getText().split()[0]))
        else:
            article_upvotes.append(0)

    max_votes = max(article_upvotes)
    index = article_upvotes.index(max_votes)

    return article_texts[index], article_links[index], max_votes


if __name__ == "__main__":
    title, link, votes = get_top_article()

    print("\n🔥 Top Hacker News Article\n")
    print(f"Title   : {title}")
    print(f"Upvotes : {votes}")
    print(f"Link    : {link}")