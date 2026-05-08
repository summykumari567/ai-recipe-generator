print("\nAI Recipe Generator\n")

# Read pantry items
with open("pantry_items.txt", "r") as file:
    items = [item.strip().lower() for item in file.readlines()]

# Simple recipe database
recipes = {
    "rice": {
        "recipe": "Vegetable Fried Rice",
        "steps": [
            "Boil rice",
            "Cook vegetables",
            "Mix rice with vegetables",
            "Add spices and serve"
        ],
        "nutrition": "Calories: 320 | Protein: 8g",
        "substitute": "Use quinoa instead of rice"
    },

    "bread": {
        "recipe": "Bread Sandwich",
        "steps": [
            "Toast bread",
            "Add vegetables",
            "Add sauce",
            "Serve hot"
        ],
        "nutrition": "Calories: 250 | Protein: 6g",
        "substitute": "Use brown bread for healthier option"
    },

    "egg": {
        "recipe": "Masala Omelette",
        "steps": [
            "Beat eggs",
            "Add onion and spices",
            "Cook on pan",
            "Serve hot"
        ],
        "nutrition": "Calories: 180 | Protein: 12g",
        "substitute": "Use tofu instead of egg"
    }
}

print("Generating Recipes...\n")

found = False

for item in items:
    if item in recipes:
        found = True

        data = recipes[item]

        print(f"Recipe: {data['recipe']}\n")

        print("Steps:")
        for step in data["steps"]:
            print(f"- {step}")

        print(f"\nNutrition: {data['nutrition']}")
        print(f"Substitution: {data['substitute']}\n")

# Save recipes
with open("recipes.txt", "w") as file:
    for item in items:
        if item in recipes:
            file.write(f"{recipes[item]['recipe']}\n")

if not found:
    print("No matching recipes found.")