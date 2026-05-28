import argparse
import threading
import time
from math import sin


def function(x):
    return sin(x)


def midpoint_integral(func, left, right, intervals):
    step = (right - left) / intervals
    result = 0.0

    for i in range(intervals):
        midpoint = left + (i + 0.5) * step
        result += func(midpoint)

    return result * step


def find_intervals(func, left, right, epsilon):
    intervals = 10

    previous_result = midpoint_integral(
        func,
        left,
        right,
        intervals,
    )

    while True:
        intervals *= 2

        current_result = midpoint_integral(
            func,
            left,
            right,
            intervals,
        )

        if abs(current_result - previous_result) < epsilon:
            return intervals

        previous_result = current_result


class ParallelIntegral:
    def __init__(
        self,
        func,
        left,
        right,
        intervals,
        threads_count,
    ):
        self.func = func
        self.left = left
        self.right = right
        self.intervals = intervals
        self.threads_count = threads_count

        self.result = 0.0
        self.lock = threading.Lock()

    def worker(
        self,
        left,
        right,
        intervals,
    ):
        partial_result = midpoint_integral(
            self.func,
            left,
            right,
            intervals,
        )

        with self.lock:
            self.result += partial_result

    def calculate(self):
        threads = []

        part_length = (
            self.right - self.left
        ) / self.threads_count

        part_intervals = (
            self.intervals // self.threads_count
        )

        for i in range(self.threads_count):
            part_left = (
                self.left + i * part_length
            )

            if i == self.threads_count - 1:
                part_right = self.right
            else:
                part_right = (
                    part_left + part_length
                )

            thread = threading.Thread(
                target=self.worker,
                args=(
                    part_left,
                    part_right,
                    part_intervals,
                ),
            )

            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        return self.result


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--threads",
        type=int,
        default=4,
        help="Number of threads",
    )

    args = parser.parse_args()

    if args.threads <= 0:
        print("Threads count must be positive")
        return

    left = 0
    right = 3.1415926535
    epsilon = 1e-6

    intervals = find_intervals(
        function,
        left,
        right,
        epsilon,
    )

    start_time = time.perf_counter()

    single_result = midpoint_integral(
        function,
        left,
        right,
        intervals,
    )

    single_time = (
        time.perf_counter() - start_time
    )

    parallel_integral = ParallelIntegral(
        function,
        left,
        right,
        intervals,
        args.threads,
    )

    start_time = time.perf_counter()

    parallel_result = (
        parallel_integral.calculate()
    )

    parallel_time = (
        time.perf_counter() - start_time
    )

    print("\nSingle-threaded version")
    print(f"Result: {single_result}")
    print(f"Time: {single_time:.6f} seconds")

    print("\nParallel version")
    print(f"Threads: {args.threads}")
    print(f"Result: {parallel_result}")
    print(f"Time: {parallel_time:.6f} seconds")


if __name__ == "__main__":
    main()
