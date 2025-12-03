from analytics import *
from config import *

def main():
    researcher = Research()
    data = researcher.file_reader(has_header)
    count = researcher.Analytics.counts(data)
    fract = researcher.Analytics.fractions(count)
    rand = researcher.Analytics.predict_random(count_of_samples)
    rand_count = researcher.Analytics.counts(rand)
    save_data = f"We have made {count[0] + count[1]} observations from tossing a coin: {count[0]} of them were tails and {count[1]} of \
them were heads. The probabilities are {round(fract[0], 2)}% and {round(fract[1], 2)}%, respectively. Our forecast is that in the \
next {count_of_samples} observations we will have: {rand_count[0]} tail and {rand_count[1]} heads."
    researcher.save_file(save_data, file_name, file_type=file_type)

if __name__ == '__main__':
    main()
