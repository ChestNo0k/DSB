import sys

def main():
    email = sys.argv[1]
    with open("employees.tsv", "r") as f:
        for i in f:
            line = i.split('\t')
            if line[2].strip() == email:
                print(f"Dear {line[0].strip()}, welcome to our team. We are sure that it will be a pleasure to work with" \
                      "you. That’s a precondition for the professionals that our company hires.")
                return 0
    raise KeyError("No such email in data.")

if __name__ == "__main__":
    main()