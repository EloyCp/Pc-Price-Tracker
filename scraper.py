from bs4 import BeautifulSoup
import requests

def get_price(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser") 

    name = soup.title.string.split("|")[0].strip()

    price2 = soup.find("span", id="pdp-price-current-integer")
    price_end = float(price2.text.replace(",", ".").replace("€",""))
    return name, price_end

