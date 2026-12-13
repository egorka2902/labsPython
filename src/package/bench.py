from time import perf_counter
def bench(func,repeats,n):
    results = []
    for _ in range(repeats):
        fa = perf_counter()
        func(n)
        af = float(str(perf_counter() - fa)[:9])
        results.append(af)
    return min(results)



