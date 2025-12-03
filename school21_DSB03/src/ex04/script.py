import pstats

def main():
    p = pstats.Stats('output.prof')
    p.strip_dirs().sort_stats('cumtime').print_stats(5)

if __name__ == "__main__":
    main()