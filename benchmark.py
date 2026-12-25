from statistics import median
from time import perf_counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from lab01 import calculate_sla
from lab01_numpy import calculate_sla_numpy

sizes = [100, 10_000, 1_000_000]

rng = np.random.default_rng(42)

tickets = rng.integers(1, 181, 100).tolist()
print(type(tickets))

# @pytest.mark.parametrize(
#         "calculator",
#         [calculate_sla,calculate_sla_numpy],
#         ids = ["python","numpy"]
# )


def measure_execution(calculator, tickets, repetitions=5):
    times = []
    for i in range(repetitions):
        start = perf_counter()
        _result = calculator(tickets)
        end = perf_counter()
        elapsed = end - start
        times.append(elapsed)
    # print(f"{times = }, {median(times) = }")
    return median(times)


results = []

for size in sizes:
    dic = {"size": size}

    tickets = rng.integers(1, 181, size)

    list_tickets = tickets.tolist()

    ejecucion = [
        ("list_python_time", calculate_sla, list_tickets),
        ("list_numpy_time", calculate_sla_numpy, list_tickets),
        ("array_numpy_time", calculate_sla_numpy, tickets),
    ]

    for label, function, data in ejecucion:
        result = measure_execution(function, data)
        dic[label] = result

    dic["speedup_lists"] = dic["list_python_time"] / dic["list_numpy_time"]
    dic["speedup_list_vs_arr"] = dic["list_python_time"] / dic["array_numpy_time"]

    results.append(dic)

# print(results)
df = pd.DataFrame(results)

for column in df.columns:
    if column.endswith("_time"):
        new_column = column.replace("_time", "_ms")
        df[new_column] = df[column].mul(1000)
        plt.plot(df["size"], df[new_column], label=new_column, marker="o")
print(df)

# plt.plot(df["size"],df["list_python_ms"], label='prueba')
plt.xlabel("Number of tickets")
plt.ylabel("Execution time (ms)")
plt.title("SLA Calculation Performance Benchmark")
plt.xscale("log")
plt.yscale("log")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "benchmark_performance.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.1,
    transparent=True,
)
plt.show()

# parameters path_or_buf, index, sep, columns, header, na_rep, encoding, mode
df.to_csv("benchmark_results.csv", index=False)

# if __name__ == "__main__":
#     result = measure_execution(calculate_sla,tickets,5)
#     print(result)
