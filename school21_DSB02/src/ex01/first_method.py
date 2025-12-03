class Research:
    def file_reader():
        line = ""
        with open("data.csv", 'r') as f:
            for i in f:
                line += i
        return line


if __name__ == '__main__':
    print(Research.file_reader())