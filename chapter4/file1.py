from bs4 import BeautifulSoup
import requests
# Fetch the web page
url = "https://vku.udn.vn"
response = requests.get(url)
data = response.text
# Parse the HTML content
soup = BeautifulSoup(data, 'html.parser')
# Extract specific elements
titles = soup.find_all('div')
for title in titles:
    print(title.text)