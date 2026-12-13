import csv
from .bench import bench
def z(n):
    if n <= 1:
        return n
    return z(n - 1) + z(n - 2)


def v(n):
    a,b = 0,1
    for _ in range(0, n):
        a,b = b, a+b
    return a




def writeres(r,n):
    strct = ["method","time"],["recursion", bench(z,10,10)], ["iterative",bench(v,10,10)]
    try:
        with open("fib_bench.csv",'w', encoding='utf-8',newline='') as f:
            writer = csv.writer(f)
            writer.writerows(strct)
    except csv.Error as e:
        raise e(f"error :{e}")
writeres(10,10)
