import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Website URL
url = "https://quotes.toscrape.com/"

# 2. Send request
response = requests.get(url)

# 3. Check response
if response.status_code == 200:

    # 4. Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # 5. Extract quotes and authors
    quotes_data = []

    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        quote_text = q.find("span", class_="text").text
        author = q.find("small", class_="author").text

        quotes_data.append({
            "Quote": quote_text,
            "Author": author
        })

    # 6. Convert into DataFrame
    df = pd.DataFrame(quotes_data)

    # 7. Display data
    print(df)

    # 8. Save as CSV
    df.to_csv("quotes.csv", index=False)

    print("\nData saved successfully!")

else:
    print("Website connection failed!")
