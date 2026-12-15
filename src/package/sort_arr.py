
from package.errors import NotList
from package.bench import bench
import csv
from package.gen import gen_random,pochti_sort,gen_sorted,gen_dupl,gen_reverse

def bubble(c: list):
    if not isinstance(c, list):
        raise NotList("неверный тип данных на вход")
    arr = list(c.copy())
    n = len(arr)
    if n == 0:
        return arr
    for i in range(n - 1):
        swo = False
        for j in range(n - 1 - i):     
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swo = True
        if not swo:
            break
    return arr


def merge_sort(arr: list):
    c = arr.copy()
    n = len(arr)
    
    if n <= 1:
        return arr
    if n == 0:
        return arr
    if not isinstance(c, list):
        raise NotList(f"неверный тип данных на вход")
    mid = n // 2
    left = merge_sort(c[:mid])
    right = merge_sort(c[mid:])

    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1

    return res + left[i:] + right[j:]


def writeres():
    z = [100,1000,10000]
    funcs = [gen_random,gen_sorted,gen_reverse,pochti_sort,gen_dupl]
    func_names = ["gen_random","gen_sorted","gen_reverse","pochti_sort","gen_dubl"]
    seed = 24
    strct = []
    strct.append(["genearation method","method-sort","time"])
    for b in z:
        for i,j in zip(funcs,func_names):
            cf = i(b,seed)
            strct.append([j,"-----",bench(i,5,b)])
            strct.append([j,"bubble", bench(bubble,5,cf)])
            strct.append([j,"merge",bench(merge_sort,5,cf)])
    try:
        with open("sort_bench.csv",'w', encoding='utf-8',newline='') as f:
            writer = csv.writer(f)
            writer.writerows(strct)
    except csv.Error as e:
        raise e(f"error :{e}")
