import pytest
import requests
from bs4 import BeautifulSoup
import sys


def fetch_financials(ticker):
    url = f"https://finance.yahoo.com/quote/{ticker}/financials/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.text
    else:
        raise requests.exceptions.RequestException(f"Error: {response.status_code}")


def parse_html(html_content: str, row_name: str):
    if html_content:
        soup = BeautifulSoup(html_content, "html.parser")
        table_select = soup.select('[class^="table"]')
        if table_select:
            table = list(
                map(
                    lambda line: [" ".join(line.split(" ")[:-5]).strip()]
                    + line.split(" ")[-5:],
                    table_select[0].text.split("   "),
                )
            )
            data = None
            for row in table:
                if row[0] == row_name:
                    data = tuple(row)
                    break
            if data:
                return data
            raise ValueError(f"There is no such thing as {row_name}")
        else:
            raise ValueError("No such tiker")
    else:
        return None


def main():
    data = None
    ticker, row_name = sys.argv[1:] if len(sys.argv) == 3 else (None, None)
    if ticker and row_name:
        html_content = fetch_financials(ticker)
        data = parse_html(html_content, row_name)
    if data:
        print(data)
    else:
        print("Something go wrong")


def test_fetch_financials():
    html_content = fetch_financials("AAPL")
    assert html_content is not None


def test_parse_html_total_revenue():
    data = parse_html(fetch_financials("AAPL"), "Total Revenue")
    assert isinstance(data, tuple)
    assert data[0] == "Total Revenue"


def test_parse_html_invalid_row():
    with pytest.raises(ValueError, match="There is no such thing as Invalid Row"):
        parse_html(fetch_financials("AAPL"), "Invalid Row")


def test_parse_html_invalid_ticker():

    with pytest.raises(ValueError):
        parse_html(fetch_financials("INVALIDTICKER"), "Don't care")


if __name__ == "__main__":
    main()
