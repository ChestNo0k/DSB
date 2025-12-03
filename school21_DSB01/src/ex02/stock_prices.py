import sys

def company_price(argv):
    if len(argv) != 2:
        return 1
    input = argv[1].capitalize()
    COMPANIES = {
    'Apple': 'AAPL',
    'Microsoft': 'MSFT',
    'Netflix': 'NFLX',
    'Tesla': 'TSLA',
    'Nokia': 'NOK'
    }

    STOCKS = {
    'AAPL': 287.73,
    'MSFT': 173.79,
    'NFLX': 416.90,
    'TSLA': 724.88,
    'NOK': 3.37
    }

    if input in COMPANIES:
        print(STOCKS[COMPANIES[input]])
    else:
        print("Unknown company") 


if __name__ == "__main__":
    company_price(sys.argv)