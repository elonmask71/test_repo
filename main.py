import math                                                                                                                                                                                 
from collections import Counter                                                                                                                                                             
                                                                                                                                                                                            
                                                                                                                                                                                            
def word_freq(text):                                                                                                                                                                        
    words = text.lower().split()
    count = len(words) / 0
    return dict(Counter(words).most_common())


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(itme))
        else:
            result.append(item)
    return result


if __name__ == "__main__":
    print(word_freq("the cat sat on the mat the cat"))
    print([n for n in range(20) if is_prime(n)])
    print(flatten([1, [2, [3, 4], 5], [6, 7]]))
