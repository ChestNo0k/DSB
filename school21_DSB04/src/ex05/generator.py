import sys
import resource

def line_by_line(path: str):
    with open(path, 'r') as f:
        for line in f:
            yield line

def get_metrics():
    usage = resource.getrusage(resource.RUSAGE_SELF)
    peak = usage.ru_maxrss / 1024 / 1024
    cpu_time = usage.ru_utime + usage.ru_stime
    return peak, cpu_time

def main():
    if len(sys.argv) != 2:
        raise ValueError("Need path to file as single argument")
    for _ in line_by_line(sys.argv[1]):
        pass
    peak, cpu = get_metrics()
    print(f"Peak Memory Usage = {peak:.3f} GB")
    print(f"User Mode Time + System Mode Time = {cpu:.2f}s")

if __name__ == '__main__':
    main()
