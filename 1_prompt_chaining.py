# AGENTIC AI WORKFLOW 1: PROMPT CHAINING

# STEP 1: USER INPUT

destination = input("Enter your destination: ")
budget = int(input("Enter your budget (Rs.): "))
days = int(input("Enter number of travel days: "))


# STEP 2: FIRST TASK - UNDERSTAND REQUIREMENTS

def understand_requirements(destination, budget, days):

    print("\nSTEP 1: Understanding Requirements")

    requirements = {
        "destination": destination,
        "budget": budget,
        "days": days
    }

    print(requirements)

    return requirements


# STEP 3: SECOND TASK - GENERATE TRAVEL PLAN

def generate_plan(requirements):

    print("\nSTEP 2: Generating Travel Plan")

    plan = [
        f"Visit popular attractions in {requirements['destination']}",
        "Explore local sightseeing places",
        "Enjoy local food",
        "Plan affordable accommodation"
    ]

    for item in plan:
        print("-", item)

    return plan


# STEP 4: THIRD TASK - CREATE FINAL ITINERARY

def create_itinerary(requirements, plan):

    print("\nSTEP 3: Creating Final Itinerary")

    for day in range(1, requirements["days"] + 1):
        print(f"Day {day}: {plan[(day - 1) % len(plan)]}")

    print("\nBudget: Rs.", requirements["budget"])


# STEP 5: EXECUTE PROMPT CHAINING

requirements = understand_requirements(destination, budget, days)

plan = generate_plan(requirements)

create_itinerary(requirements, plan)


print("\nTravel Planning Completed!")