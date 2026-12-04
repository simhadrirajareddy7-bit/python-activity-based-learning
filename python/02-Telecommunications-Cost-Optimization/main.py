
# Multi-Plan Telecommunications Cost Optimization

plans = [
    ("Basic", 149, 2, 200, 28, 20, 0.50),
    ("Smart", 249, 5, 500, 28, 15, 0.40),
    ("Premium", 399, 10, 1000, 56, 10, 0.30),
    ("Unlimited", 599, 20, 1500, 84, 5, 0.20)
]

print("===== TELECOMMUNICATION PLAN OPTIMIZER =====")

data_needed = float(input("Enter required data usage in GB: "))
calls_needed = int(input("Enter required call minutes: "))
validity_needed = int(input("Enter required validity in days: "))
budget = float(input("Enter your budget in Rs.: "))

lowest_cost = None
best_plan = ""

print("\n===== PLAN COMPARISON =====")

for plan in plans:

    name, price, data_limit, call_limit, validity, data_rate, call_rate = plan

    extra_data = max(0, data_needed - data_limit)
    extra_calls = max(0, calls_needed - call_limit)

    extra_data_cost = extra_data * data_rate
    extra_call_cost = extra_calls * call_rate

    total_cost = price + extra_data_cost + extra_call_cost

    print("\nPlan:", name)
    print("Base Price: Rs.", price)
    print("Extra Data Charge: Rs.", round(extra_data_cost, 2))
    print("Extra Call Charge: Rs.", round(extra_call_cost, 2))
    print("Total Cost: Rs.", round(total_cost, 2))

    if validity >= validity_needed and total_cost <= budget:

        print("Status: Eligible")

        if lowest_cost is None or total_cost < lowest_cost:
            lowest_cost = total_cost
            best_plan = name

    else:
        print("Status: Not Eligible")

        if validity < validity_needed:
            print("Reason: Insufficient validity")

        if total_cost > budget:
            print("Reason: Budget exceeded")

print("\n===== FINAL RECOMMENDATION =====")

if lowest_cost is None:
    print("No eligible mobile plan found.")

else:
    print("Best Plan:", best_plan)
    print("Total Cost: Rs.", round(lowest_cost, 2))
