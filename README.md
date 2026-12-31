# Ticket Data Toolkit

[![Continuous Integration](https://github.com/MauricioCifuentes2000/ticket-data-toolkit/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/MauricioCifuentes2000/ticket-data-toolkit/actions/workflows/ci.yml)

## Project Overview

Ticket Data Toolkit is a Python-based tool designed to calculate Service Level Agreement (SLA) compliance for IT service desk tickets and evaluate the computational performance of different implementations.

The project compares traditional Python programming with NumPy vectorization to determine how execution time changes as the volume of data increases.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language and business logic. |
| NumPy | Numerical computing and vectorized operations. |
| pandas | Data manipulation, transformation and analysis. |
| Matplotlib | Data visualization. |
| pytest | Automated unit testing. |
| uv | Python project, dependency and virtual environment management. |
| Git | Version control. |

## Methodology

### 1. Native Python Implementation

The `calculate_sla()` function uses native Python data structures, loops and conditional statements to calculate:

- Total tickets.
- Compliant tickets.
- Non-compliant tickets.
- SLA compliance rate.

The SLA threshold is configurable, with a default value of 60 minutes. The function also validates empty inputs.

### 2. NumPy Implementation

The `calculate_sla_numpy()` function implements the same business logic using vectorized operations and Boolean masking.

It accepts Python lists and NumPy arrays through `np.asarray()`, reducing unnecessary data copies when the input is already a compatible array.

### 3. Automated Testing

Both implementations are evaluated using seven unit test scenarios, covering normal cases, empty inputs, SLA boundaries and configurable thresholds.

Pytest parametrization enables the same test cases to be executed against both implementations, resulting in 14 automated tests.

### 4. Performance Benchmark

The benchmark compares three scenarios:

- Native Python with lists.
- NumPy with lists.
- NumPy with arrays.

Each scenario is evaluated with 100, 10,000 and 1,000,000 synthetically generated tickets.

Five executions are performed for each combination, and the median execution time is recorded using `perf_counter()`.

A fixed random seed ensures reproducibility of the generated data.

The speedup is calculated by dividing the native Python execution time by the corresponding NumPy execution time.

### 5. Data Analysis and Visualization

Benchmark results are transformed into a pandas DataFrame, converted from seconds to milliseconds and visualized using Matplotlib with logarithmic axes.

The results are exported as CSV and PNG files.

## Results

The benchmark demonstrates that native Python can be more efficient for small datasets. However, NumPy shows significant performance improvements when processing larger datasets, particularly when receiving arrays directly.

The results highlight the computational cost of data conversion and the benefits of vectorized operations.

The following table presents the results of a representative benchmark execution:

|Tickets|Python (ms)|NumPy list (ms)|NumPy array (ms)|Array speedup|
|:---:|:---:|:---:|:---:|:---:|
|100|0.0054|0.0231|0.0127|0.43x|
|10,000|0.5640|0.5339|0.0513|10.99x|
|1,000,000|69.7692|57.6654|3.7921|18.40x|

![Performance Benchmark](benchmark_performance.png)

## Business Applications

This tool has several potential business applications, including:

- Automated IT service desk reporting.
- SLA monitoring and compliance analysis.
- Large-scale ticket analytics.
- Performance optimization of operational reporting systems.

By adapting technical solutions to real-world business problems, a script like this can become a component of a larger product or automated workflow.

Development, automated testing, and performance benchmarking help ensure that individual system components operate reliably and efficiently.

## Installation

Ensure that uv is installed on your system.

From the project directory, run:

`uv sync`

## Usage

Run the performance benchmark:

`uv run python benchmark.py`

## Testing

Execute the automated unit tests:

`uv run python -m pytest -v`

## Continuos Integration

The project uses GitHub Actions to implement a Continuous Integration (CI) workflow, defined in .github/workflows/ci.yml.

The workflow is triggered by pushes to the main branch and pull requests targeting main.

The quality-checks job runs on an Ubuntu runner and performs the following steps:

Checks out the repository.

Installs uv and configures the Python environment.

Installs project dependencies using uv sync --locked to ensure dependency reproducibility.

Executes automated unit tests using pytest.

Performs static code analysis using Ruff.

Verifies code formatting without modifying the source files.

A branch protection ruleset is configured to require pull requests and successful status checks before merging changes into main.

This establishes an automated quality gate that helps prevent changes that fail the configured checks from being integrated into the main branch.

## Conclusions

This project demonstrates the importance of evaluating performance through reproducible experiments rather than assuming that a particular technology is always more efficient.

The results also highlight how data representation, memory management and vectorization influence computational performance.

Execution times may vary depending on hardware, system load and software versions.