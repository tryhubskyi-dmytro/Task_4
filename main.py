import concurrent.futures
import time
import os


def collatz_steps(n: int) -> int:
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


def run_sequential(N: int):
    start = time.time()
    results = [collatz_steps(i) for i in range(1, N + 1)]
    return time.time() - start, results


def run_threads(N: int, workers: int):
    start = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(
            executor.map(collatz_steps, range(1, N + 1), chunksize=10_000)
        )
    return time.time() - start, results


def run_processes(N: int, workers: int):
    start = time.time()
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as executor:
        results = list(
            executor.map(collatz_steps, range(1, N + 1), chunksize=10_000)
        )
    return time.time() - start, results


def main():
    N = 100_000
    WORKERS = os.cpu_count()

    print(f"Діапазон: 1..{N}")
    print(f"Кількість ядер CPU: {WORKERS}\n")

    t_seq, res_seq = run_sequential(N)
    t_thr, res_thr = run_threads(N, WORKERS)
    t_proc, res_proc = run_processes(N, WORKERS)

    assert res_seq == res_thr == res_proc, "Результати різні!"

    print("=== РЕЗУЛЬТАТИ ===")
    print(f"Послідовно:        {t_seq:.3f} с")
    print(f"Потоки:            {t_thr:.3f} с")
    print(f"Процеси:           {t_proc:.3f} с\n")

    print("=== ПРИСКОРЕННЯ ===")
    print(f"Потоки vs послідовно:  {t_seq / t_thr:.2f}×")
    print(f"Процеси vs послідовно: {t_seq / t_proc:.2f}×")


if __name__ == "__main__":
    main()
