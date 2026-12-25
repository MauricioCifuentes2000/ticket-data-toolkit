import numpy as np

tickets = np.array([35, 90, 15, 60, 120])

mask = tickets <= 60

# print(tickets)
# print(mask)
# print(mask.sum())
# print(mask.mean())


def calculate_sla_numpy(tickets, sla_limit=60):

    tickets = np.asarray(tickets)

    if tickets.size == 0:
        raise ValueError("Lista de tickets vacia")

    mask = tickets <= sla_limit
    result = {
        "total": tickets.size,
        "compliant": int(mask.sum()),
        "non_compliant": int(tickets.size - mask.sum()),
        "compliance_rate": float(mask.mean()),
    }
    return result


if __name__ == "__main__":
    result = calculate_sla_numpy([30, 40, 50, 60, 70, 80, 20])
    print(result)
