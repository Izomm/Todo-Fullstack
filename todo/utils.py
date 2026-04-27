import random

def randomIds(total):
    lst = []

    for i in range(5):

        lst.append(random.randint(0, total))
        myset = set(lst)

    return myset


