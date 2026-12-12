import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def sendHTTP():
    website_url = "https://211oc.org/get-help/"
    headers = {"User-Agent": "CommunityAidAI/0.1 (contact: riyajain0520@gmail.com)"}
    output = requests.get(website_url, headers=headers) 
    status_code = output.status_code
    content = output.text
    print(status_code)
    soup = BeautifulSoup(content, "html.parser")
    find_anchor = soup.find_all("a")
    provider_urls= set()
    for link in find_anchor:
        url = link["href"]
        if "/providers/" in url:
            print("already here")
            text= link.get_text()
            full_url = urljoin("https://211oc.org", url)
            provider_urls.add(full_url)
    print(provider_urls)
sendHTTP()