import sys
import resource

def read_all_lines(path: str):
    with open(path, 'r') as f:
        return f.readlines()

def get_metrics():
    usage = resource.getrusage(resource.RUSAGE_SELF)
    peak = usage.ru_maxrss / 1024 / 1024
    cpu_time = usage.ru_utime + usage.ru_stime
    return peak, cpu_time

def main():
    if len(sys.argv) != 2:
        raise ValueError("Need path to file as single argument")
    data = read_all_lines(sys.argv[1])
    for _ in data:
        pass
    peak, cpu = get_metrics()
    print(f"Peak Memory Usage = {peak:.3f} GB")
    print(f"User Mode Time + System Mode Time = {cpu:.2f}s")

if __name__ == '__main__':
    main()
