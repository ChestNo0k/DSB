import timeit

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

def return_need(emails: list[str], number_of_repeat: int):
    return ((timeit.timeit(lambda: loop(emails), number=number_of_repeat), 'loop'), 
            (timeit.timeit(lambda: list_comprehension(emails), number=number_of_repeat), 'list_comprehension'), 
            (timeit.timeit(lambda: list_map(emails), number=number_of_repeat), 'map'))

def main():
    number_of_repeat = 90_000_000
    emails = ['john@gmail.com', 'james@gmail.com',
               'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com'] * 5
    ans = return_need(emails, number_of_repeat)
    print(f'it is better to use a {min(ans, key=lambda x: x[0])[1]}')
    print(*sorted([i[0] for i in ans]), sep=' vs ')


if __name__ == '__main__':
    main()