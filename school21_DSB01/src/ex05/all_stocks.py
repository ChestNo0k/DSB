import sys

def main(argv):
    if len(argv) != 2 or any((i.strip() == '' for i in argv[1].split(','))):
        return 1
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

    for line in argv[1].split(','):
        line=line.strip()
        if line.capitalize() in COMPANIES:
            print(f"{line.capitalize()} stock price is {STOCKS[COMPANIES[line.capitalize()]]}")
        elif line.upper() in STOCKS:
            print(f"{line.upper()} is a ticker symbol for {[i for i in COMPANIES if COMPANIES[i] == line.upper()][0]}")
        else:
            print(f"{line} is an unknown company or an unknown ticker symbol")


if __name__ == "__main__":
    main(sys.argv)