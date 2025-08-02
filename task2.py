from hyperLogLog import HyperLogLog
from tabulate import tabulate
import time
import json


def get_data_from_json(filepath):
    get_data = []
    with open(filepath, "r") as f:
        for line in f:
            try:
                data = json.loads(line.strip())
                IP_address = data.get("remote_addr", "")
                if IP_address.count(".") == 3:
                    get_data.append(IP_address)
            except json.JSONDecodeError:
                print("Error")
    return get_data


def exact_count(IPs):
    return len(set(IPs))


def approximate_count(IPs):
    hll = HyperLogLog(p=10)
    print("p=10, теоретична похибка ±3.25%, приблизне споживання пам'яті ~1 KB")
    for IP in IPs:
        hll.add(IP)
    return hll.count()


# вимірювання часу виконання функції
def measure_execution_time(func, *args):
    start = time.time()
    result = func(*args)
    end = time.time()
    return result, end - start


def main():
    log_file = "lms-stage-access.log"

    IPs = get_data_from_json(log_file)

    # вимірюємо час
    set_result, set_time = measure_execution_time(exact_count, IPs)
    approx_result, approx_time = measure_execution_time(approximate_count, IPs)

    # таблиця порівняння
    table = [
        ["Унікальні елементи", set_result, f"{approx_result:.1f}"],
        ["Час виконання (сек.)", f"{set_time:.3f}", f"{approx_time:.3f}"],
    ]
    headers = ["", "Точний підрахунок", "HyperLogLog"]

    print("\nРезультати порівняння:")
    print(tabulate(table, headers=headers, tablefmt="grid"))


if __name__ == "__main__":
    main()