from analytics import *
from config import *

def main():
    researcher = Research()
    try:
        data = researcher.file_reader(has_header)
        analyt = researcher.Analytics(data)
        count = analyt.counts(data)
        fract = analyt.fractions(count)
        rand = analyt.predict_random(count_of_samples)
        rand_count = analyt.counts(rand)
        save_data = f"We have made {count[0] + count[1]} observations from tossing a coin: {count[0]} of them were tails and {count[1]} of \
    them were heads. The probabilities are {round(fract[0], 2)}% and {round(fract[1], 2)}%, respectively. Our forecast is that in the \
    next {count_of_samples} observations we will have: {rand_count[0]} tail and {rand_count[1]} heads."
        researcher.save_file(save_data, file_name, file_type=file_type)
        researcher.telegram_report(0, bot_token, chat_id)
    except:
        researcher.telegram_report(1, bot_token, chat_id)

if __name__ == '__main__':
    main()
