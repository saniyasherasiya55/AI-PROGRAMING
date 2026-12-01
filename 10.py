# Program 10: Simple Rule Based System
# Application: Suggest what to do based on weather

# Each rule = (list of conditions, conclusion)
rules = [
    (["raining", "cold"], "Wear a raincoat and a jacket"),
    (["raining", "hot"], "Take an umbrella"),
    (["sunny", "hot"], "Wear light clothes and drink water"),
    (["sunny", "cold"], "Wear a sweater"),
]

print("Weather Advice System")
weather = input("Is it raining or sunny? ").strip().lower()
temp = input("Is it hot or cold? ").strip().lower()

facts = [weather, temp]
found = False

for conditions, conclusion in rules:
    # rule fires only if all its conditions are in the facts
    if all(c in facts for c in conditions):
        print("Advice:", conclusion)
        found = True

if not found:
    print("No rule matches your input.")
  
