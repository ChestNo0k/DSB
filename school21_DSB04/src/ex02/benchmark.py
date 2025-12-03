import timeit
import sys

def loop(emails: list[str]):
    ans = []
    for i in emails:
        if len(i) > 10 and i[-10:] == '@gmail.com':
            ans.append(i)
    return ans

def list_comprehension(emails: list[str]):
    return [i for i in emails if len(i) > 10 and i[-10:] == '@gmail.com']

def list_map(emails: list[str]):
    return list(map(lambda i: i if len(i) > 10 and i[-10:] == '@gmail.com' else None, emails))

def list_filter(emails: list[str]):
    return list(filter(lambda i: len(i) > 10 and i[-10:] == '@gmail.com', emails))

def return_need(name: str, emails: list[str], number_of_repeat: int):
    if name == 'loop':
        return timeit.timeit(lambda: loop(emails), number=number_of_repeat)
    elif name == 'list_comprehension':
        return timeit.timeit(lambda: list_comprehension(emails), number=number_of_repeat)
    elif name == 'map':
        return timeit.timeit(lambda: list_map(emails), number=number_of_repeat)
    elif name == 'filter':
        return timeit.timeit(lambda: list_filter(emails), number=number_of_repeat)

def main():
    argv = sys.argv
    if len(argv) != 3 or argv[1] not in ('loop', 'list_comprehension', 'map', 'filter') or not argv[2].isdigit():
        raise ValueError("Wrong arguments")
    emails = ['john@gmail.com', 'james@gmail.com',
               'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com'] * 5
    print(return_need(argv[1], emails, int(argv[2])))


if __name__ == '__main__':
    main()