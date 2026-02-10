from pprint import pprint

import requests
from bs4 import BeautifulSoup

KEYWORDS = ['Kubernetes', 'фото', 'web', 'python']



main_response = requests.get("https://habr.com/ru/articles/")
main_html_data = main_response.text
main_soup = BeautifulSoup(main_html_data, features='html.parser')

articles_list_tag = main_soup.find("div", class_="tm-articles-list")
parsed_data = []

for article_tag in articles_list_tag.find_all("article"):
    h2_tag = article_tag.find("h2", class_="tm-title tm-title_h2")
    a2_tag = h2_tag.find("a", class_="tm-title__link")
    time_tag = article_tag.find("time")

    header = h2_tag.text.strip()
    link_relative = a2_tag["href"]
    link_absolute = f"https://habr.com{link_relative}"
    publication_time = time_tag["datetime"]

    full_article_response = requests.get(link_absolute)
    full_article_html_data = full_article_response.text
    full_article_soup = BeautifulSoup(full_article_html_data, "lxml")
    full_article_tag = full_article_soup.find("div", id="post-content-body")
    full_article_text = full_article_tag.text.strip()
    if any(word in full_article_text for word in KEYWORDS):

        parsed_data.append(
            {
                "pub_time": publication_time,
                "header": header,
                "link": link_absolute,
            }
        )

pprint(parsed_data)
