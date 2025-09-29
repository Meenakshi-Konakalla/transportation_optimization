import numpy as np

def balance_problem(supply, demand, cost):
    total_supply = sum(supply)
    total_demand = sum(demand)
    if total_supply == total_demand:
        return supply, demand, cost
    if total_supply > total_demand:
        demand = np.append(demand, total_supply - total_demand)
        cost = np.hstack((cost, np.zeros((cost.shape[0], 1), dtype=int)))
    else:
        supply = np.append(supply, total_demand - total_supply)
        cost = np.vstack((cost, np.zeros((1, cost.shape[1]), dtype=int)))
    return supply, demand, cost

def vogel_approximation(supply, demand, cost):
    supply = supply.copy()
    demand = demand.copy()
    allocation = np.zeros_like(cost)
    while np.any(supply > 0) and np.any(demand > 0):
        row_penalty = []
        for i in range(len(supply)):
            if supply[i] == 0:
                row_penalty.append(-1)
                continue
            row = [cost[i][j] for j in range(len(demand)) if demand[j] > 0]
            sorted_row = sorted(row)
            row_penalty.append(sorted_row[1] - sorted_row[0] if len(row) > 1 else 0)
        col_penalty = []
        for j in range(len(demand)):
            if demand[j] == 0:
                col_penalty.append(-1)
                continue
            col = [cost[i][j] for i in range(len(supply)) if supply[i] > 0]
            sorted_col = sorted(col)
            col_penalty.append(sorted_col[1] - sorted_col[0] if len(col) > 1 else 0)
        if max(row_penalty) >= max(col_penalty):
            i = row_penalty.index(max(row_penalty))
            j = np.argmin([cost[i][j] if demand[j] > 0 else np.inf for j in range(len(demand))])
        else:
            j = col_penalty.index(max(col_penalty))
            i = np.argmin([cost[i][j] if supply[i] > 0 else np.inf for i in range(len(supply))])
        qty = min(supply[i], demand[j])
        allocation[i][j] = qty
        supply[i] -= qty
        demand[j] -= qty
    return allocation

def get_uv(allocation, cost):
    m, n = cost.shape
    u = [None] * m
    v = [None] * n
    u[0] = 0
    while True:
        updated = False
        for i in range(m):
            for j in range(n):
                if allocation[i][j] > 0 and u[i] is not None and v[j] is None:
                    v[j] = cost[i][j] - u[i]
                    updated = True
        for j in range(n):
            for i in range(m):
                if allocation[i][j] > 0 and v[j] is not None and u[i] is None:
                    u[i] = cost[i][j] - v[j]
                    updated = True
        if not updated:
            break
    return u, v

def modi_method(cost, allocation):
    for _ in range(100):
        u, v = get_uv(allocation, cost)
        u = [val if val is not None else 0 for val in u]
        v = [val if val is not None else 0 for val in v]

        delta = cost - np.add.outer(u, v)
        if np.all((allocation > 0) | (delta >= 0)):
            break
        i, j = np.unravel_index(np.argmin(delta * (allocation == 0)), delta.shape)
        allocation[i][j] = 0
    return allocation


def compute_optimization(supply, demand, cost):
    supply = np.array(supply)
    demand = np.array(demand)
    cost = np.array(cost)
    supply, demand, cost = balance_problem(supply, demand, cost)
    allocation = vogel_approximation(supply, demand, cost)
    allocation = modi_method(cost, allocation)
    total_cost = int(np.sum(allocation * cost))
    return allocation.astype(int).tolist(), total_cost
