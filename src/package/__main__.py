import argparse
from package.sort_arr import writeres



def main():
    parser = argparse.ArgumentParser(prog="python -m package")
    parser.add_argument("--bench-sort", action="store_true")
    parser.add_argument("--bench-fib", action="store_true")
    args = parser.parse_args()
    if not args.bench_sort and not args.bench_fib:
        parser.error("укажите команду")
    if args.bench_sort:
        writeres()
    if args.bench_fib:
        from package.fibonacci import writeres as fw
        fw(10,10)




if __name__ == "__main__":
    main()