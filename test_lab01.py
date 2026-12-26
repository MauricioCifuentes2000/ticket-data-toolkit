import pytest

from lab01 import calculate_sla
from lab01_numpy import calculate_sla_numpy


@pytest.mark.parametrize(
    "calculator", [calculate_sla, calculate_sla_numpy], ids=["python", "numpy"]
)
def test_normal_case(calculator):
    result = calculator([35, 90, 15, 60, 120])

    assert result["total"] == 5
    assert result["compliant"] == 3
    assert result["non_compliant"] == 2
    assert result["compliance_rate"] == pytest.approx(0.6)


@pytest.mark.parametrize(
    "calculator", [calculate_sla, calculate_sla_numpy], ids=["python", "numpy"]
)
def test_empty_list(calculator):
    with pytest.raises(ValueError):
        calculator([])


@pytest.mark.parametrize(
    "calculator", [calculate_sla, calculate_sla_numpy], ids=["python", "numpy"]
)
def test_all_compliant(calculator):
    result = calculator([10, 20, 30])

    assert result["compliance_rate"] == 1


@pytest.mark.parametrize(
    "calculator", [calculate_sla, calculate_sla_numpy], ids=["python", "numpy"]
)
def test_none_compliant(calculator):
    result = calculator([70, 80, 90])

    assert result["compliance_rate"] == 0


@pytest.mark.parametrize(
    "calculator", [calculate_sla, calculate_sla_numpy], ids=["python", "numpy"]
)
def test_exact_limit(calculator):
    result = calculator([60])

    assert result["compliance_rate"] == 1


@pytest.mark.parametrize(
    "calculator", [calculate_sla, calculate_sla_numpy], ids=["python", "numpy"]
)
def test_custom_limit(calculator):
    result = calculator([35, 90, 15, 60, 120], 30)

    assert result["compliance_rate"] == pytest.approx(0.2)


@pytest.mark.parametrize(
    "calculator", [calculate_sla, calculate_sla_numpy], ids=["python", "numpy"]
)
def test_sla_boundary(calculator):
    result = calculator([59, 60, 61])

    assert result["total"] == 3
    assert result["compliant"] == 2
    assert result["non_compliant"] == 2
