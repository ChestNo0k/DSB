import timeit
import random
from collections import Counter

def count_manual(data: list[int]):
    freq = {}
    for i in data:
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1
    return freq

def count_counter(data: list[int]):
    return Counter(data)

def top_manual(data: list[int]):
    freq = count_manual(data)
    return sorted(freq.items(), key=lambda x: x[1], reverse=True)[:10]

def top_counter(data: list[int]):
    return Counter(data).most_common(10)

def return_need(name: str, data: list[int]):
    if name == 'my_count':
        return timeit.timeit(lambda: count_manual(data), number=1)
    elif name == 'counter_count':
        return timeit.timeit(lambda: count_counter(data), number=1)
    elif name == 'my_top':
        return timeit.timeit(lambda: top_manual(data), number=1)
    elif name == 'counter_top':
        return timeit.timeit(lambda: top_counter(data), number=1)

def main():
    data = [random.randint(0, 100) for _ in range(1_000_000)]
    print("my function:", return_need('my_count', data))
    print("Counter:", return_need('counter_count', data))
    print("my top:", return_need('my_top', data))
    print("Counter's top:", return_need('counter_top', data))

if __name__ == '__main__':
    main()
