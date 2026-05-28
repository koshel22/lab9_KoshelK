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


def calculate_integral(func, left, right, epsilon=1e-6):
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
            return current_result

        previous_result = current_result


def main():
    result = calculate_integral(
        function,
        0,
        3.1415926535,
    )

    print(f"Integral result: {result}")


if __name__ == "__main__":
    main()
