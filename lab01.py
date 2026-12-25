def calculate_sla(tickets, sla_limit=60):
    n_compliant, n_non_compliant = 0, 0

    if not tickets:
        raise ValueError("Lista de tickets vacia")

    for element in tickets:
        if element <= sla_limit:
            # print(f'if {element = } lower than {sla_limit = }')
            n_compliant += 1
            # print(f'{n_compliant = }')
        else:
            # print(f'else {n_non_compliant = }')
            n_non_compliant += 1
            # print(f'{n_compliant = }')
    result = {
        "total": len(tickets),
        "compliant": n_compliant,
        "non_compliant": n_non_compliant,
        "compliance_rate": (n_compliant / len(tickets)),
    }
    return result
    # print(f'Total tickets: {len(tickets)}')
    # print(f'Compliant tickets: {n_compliant}')
    # print(f'Non-compliant tickets: {n_non_compliant}')
    # print(f'SLA compliance: {(n_compliant/len(tickets)):.2%}')


if __name__ == "__main__":
    result = calculate_sla([35, 12, 32, 60, 70, 70, 70])
    print(result)
