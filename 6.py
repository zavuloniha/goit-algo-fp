
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


# Greedy approach
def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(),
                          key=lambda x: x[1]["calories"] / x[1]["cost"],
                          reverse=True)

    total_calories = 0
    remaining_budget = budget
    chosen_items = []

    for item, details in sorted_items:
        if details["cost"] <= remaining_budget:
            chosen_items.append(item)
            total_calories += details["calories"]
            remaining_budget -= details["cost"]

    return total_calories, budget - remaining_budget, chosen_items


# Dynamic Programming approach
def dynamic_programming(items, budget):
    item_names = list(items.keys())
    n = len(item_names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = item_names[i - 1]
        cost = items[item]["cost"]
        calories = items[item]["calories"]

        for w in range(1, budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + calories)
            else:
                dp[i][w] = dp[i - 1][w]

    chosen_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            item = item_names[i - 1]
            chosen_items.append(item)
            w -= items[item]["cost"]

    chosen_items.reverse()
    total_calories = dp[n][budget]
    total_cost = sum(items[i]["cost"] for i in chosen_items)

    return total_calories, total_cost, chosen_items


if __name__ == '__main__':
    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)

    print("Greedy algorithm result:", greedy_result)
    print("Dynamic programming result:", dp_result)
