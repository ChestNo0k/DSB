import timeit

def loop(emails: list[str]):
    ans = []
    for i in emails:
        if len(i) > 10 and i[-10:] == '@gmail.com':
            ans.append(i)
    return ans

def list_comprehensions(emails: list[str]):
    return [i for i in emails if len(i) > 10 and i[-10:] == '@gmail.com']

def main():
    number_of_repeat = 90_000_000
    emails = ['john@gmail.com', 'james@gmail.com',
               'alice@yahoo.com', 'anna@live.com', 'philipp@gmail.com'] * 5
    time_loop = timeit.timeit(lambda: loop(emails), number=number_of_repeat)
    time_comp = timeit.timeit(lambda: list_comprehensions(emails), number=number_of_repeat)
    ans = "a list comprehension" if time_comp < time_loop else "a loop"
    print(f'it is better to use a list {ans}')
    print(min(time_comp, time_loop), "vs", max(time_comp, time_loop))
    

if __name__ == '__main__':
    main()