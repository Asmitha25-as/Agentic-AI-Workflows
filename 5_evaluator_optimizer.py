
# AGENTIC AI WORKFLOW 5: EVALUATOR-OPTIMIZER

print("AI TRAVEL PLANNING AGENT")

destination = input("Enter your destination: ")
budget = int(input("Enter your budget (Rs.): "))

# STEP 1: GENERATE TRAVEL PLAN

def generate_plan():
    return [
        "Visit popular tourist attractions",
        "Stay in affordable hotels",
        "Enjoy local food"
    ]

plan = generate_plan()

print("\nGENERATED TRAVEL PLAN")

for task in plan:
    print("-", task)

# STEP 2: EVALUATE PLAN

print("\nEvaluating travel plan...")

estimated_cost = 10000

# STEP 3: OPTIMIZE PLAN

if budget >= estimated_cost:
    print("Evaluation: Budget is sufficient.")
    print("Estimated trip cost: Rs.", estimated_cost)

elif budget >= 5000:
    print("Evaluation: Budget is limited.")
    print("Optimizing travel plan...")

    plan = [
        "Visit free tourist attractions",
        "Stay in budget hostels",
        "Choose affordable local food"
    ]

else:
    print("Evaluation: Insufficient budget.")
    print("A trip to", destination, "is not feasible within this budget.")
    plan = []

# STEP 4: FINAL OUTPUT

if plan:
    print("\nOPTIMIZED TRAVEL PLAN")

    for task in plan:
        print("-", task)
else:
    print("\nNo travel plan generated.")
    print("Please increase your budget.")

print("\nTravel Planning Completed!")
