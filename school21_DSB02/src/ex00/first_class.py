class Must_read:
    with open("data.csv", 'r') as f:
        for i in f:
            print(i, end='') 

if __name__ == '__main__':
    Must_read