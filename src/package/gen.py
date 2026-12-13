from random import randint,Random

def gen_random(n, seed=None):
    rng = Random(seed)
    return [rng.randint(-1000,1000) for _ in range(n)]


def gen_sorted(n, seed= None):
    return sorted(gen_random(n,seed))

def gen_reverse(n, seed= None):
    return gen_sorted(n,seed)[::-1]


def pochti_sort(n,seed=None):
    rng = Random(seed)
    arr = sorted(gen_random(n, seed))
    for _ in range(n // 5):   
        i, j = rng.randrange(n), rng.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

def gen_dupl(n, seed=None):
    rng = Random(seed)
    return [rng.choice([1, 2, 3]) for _ in range(n)]