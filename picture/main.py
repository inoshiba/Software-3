import shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time
from multiprocessing import Pool, cpu_count, freeze_support
from math import isqrt

def sort_files(source, dist, executor):
    for item in source.iterdir():
        if item.is_dir():
            sort_files(item, dist, executor)
        else:
            ext = item.suffix[1:] or "no_ext"
            target_dir = dist / ext
            target_dir.mkdir(parents=True, exist_ok=True)
            executor.submit(shutil.copy, item, target_dir / item.name)

def factorize(*numbers):
    result = []
    for number in numbers:
        divisors = set()
        for i in range(1, isqrt(number)+1):
            if number % i == 0:
                divisors.add(i)
                divisors.add(number // i)
        result.append(sorted(divisors))
    return result

def find_divisors_fast(n):
    divisors = set()
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            divisors.add(i)
            divisors.add(n // i)
    return sorted(divisors)

def factorize_parallel(*numbers):
    with Pool(cpu_count()) as pool:
        results = pool.map(find_divisors_fast, numbers)
    return results

if __name__ == "__main__":
    freeze_support()
    
    source = Path("picture")
    dist = Path("dist")
    dist.mkdir(exist_ok=True)

    with ThreadPoolExecutor() as executor:
        sort_files(source, dist, executor)

    start = time.time()
    factorize(128, 255, 99999, 10651060)
    end = time.time()
    print("Sync time:", end - start)

    start = time.time()
    factorize_parallel(128, 255, 99999, 10651060)
    end = time.time()
    print("Parallel time:", end - start)
