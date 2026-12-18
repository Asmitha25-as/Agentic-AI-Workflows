# AGENTIC AI WORKFLOW 2: ROUTING

print("AI TRAVEL PLANNING AGENT")

def hotel_agent():
    print("\nHOTEL AGENT")
    print("Finding affordable hotels...")
    print("Suggested: Budget hotels and homestays.")

def places_agent():
    print("\nPLACES AGENT")
    print("Finding tourist attractions...")
    print("Suggested: Museums, beaches and sightseeing spots.")

def budget_agent():
    print("\nBUDGET AGENT")
    print("Calculating travel expenses...")
    print("Estimated expenses: Accommodation, food and transportation.")

# USER INPUT
while True:
    request = input("\nWhat do you need help with? ").lower()

    if any(word in request for word in ["hotel", "stay", "room", "accommodation"]):
        hotel_agent()

    elif any(word in request for word in ["place", "visit", "attraction", "tourist", "sightseeing"]):
        places_agent()

    elif any(word in request for word in ["budget", "cost", "expense", "calculate", "money", "price"]):
        budget_agent()

    else:
        print("\nSorry! I could not identify your request.")

    print("\nRequest Processing Completed!")