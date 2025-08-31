
'''
https://python.langchain.com/docs/introduction/
https://python.langchain.com/docs/concepts/
https://python.langchain.com/docs/tutorials/
'''

import threading
import requests
from bs4 import BeautifulSoup

urls = [
    "https://python.langchain.com/docs/introduction/",
    "https://python.langchain.com/docs/concepts/",
    "https://python.langchain.com/docs/tutorials/"
]

def fetchContent(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    print(soup.text)
    print(f"Fetched {len(soup.text)} characters from {url}")
    
threads = []

for url in urls:
    thread = threading.Thread(target=fetchContent, args=(url,))    
    threads.append(thread)
    thread.start()
    
    
for thread in threads:
    thread.join()    
    
print("All web pages fetched")