def read_and_write():
    data = []
    in_string = False
    with open('ds.csv', 'r') as csvfile:
        for line in csvfile:
            for sym in line:
                if sym == '\"':
                    in_string = not in_string 
                if sym == ',' and in_string:
                    data.append(',')
                elif sym == ',':
                    data.append('\t')
                else:
                    data.append(sym)
    with open('ds.tsv', 'w+') as csvfile:
        csvfile.write(''.join(data))

if __name__ == "__main__":
    read_and_write()