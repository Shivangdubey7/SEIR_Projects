import sys
from bs4 import BeautifulSoup
import requests

def pageExtracting():
    if len(sys.argv) < 2: return ""
    url = sys.argv[1]
    if url.startswith("https://") == False:
        url = "https://" + url

    html = requests.get(url, timeout=10, headers={
        "User-Agent" : "Mozilla/5.0"
    }).text

    sp = BeautifulSoup(html, 'html.parser')
    print("Title of the webpage")
    print(sp.title.string)
    print()

    print("Body document")
    print(" ".join(sp.body.stripped_strings))

    print("All links:")
    links = [a['href'] for a in sp.find_all('a')]
    for link in links:
        print(link)

pageExtracting()