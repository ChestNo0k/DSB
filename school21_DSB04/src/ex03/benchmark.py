import timeit
import sys
from functools import reduce

def loop(array: list[int]):
    sum = 0
    for i in array:
        sum += i**2
    return sum

def reducer(array: list[int]):
    return reduce(lambda x, y: x + y**2, array, initial=0)

def return_need(name: str, array: list[int], number_of_repeat: int):
    if name == 'loop':
        return timeit.timeit(lambda: loop(array), number=number_of_repeat)
    elif name == 'reduce':
        return timeit.timeit(lambda: reducer(array), number=number_of_repeat)

def main():
    argv = sys.argv
    if len(argv) != 4 or argv[1] not in ('loop', 'reduce') or not argv[2].isdigit() or not argv[3].isdigit():
        raise ValueError("Wrong arguments")
    number_of_repeat = int(argv[2])
    n = int(argv[3])
    array = [i for i in range(1, n+1)]
    print(return_need(argv[1], array, number_of_repeat))
    

if __name__ == '__main__':
    main()