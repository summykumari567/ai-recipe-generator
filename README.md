# AI Recipe Generator

AI Recipe Generator is a Python-based smart cooking assistant that generates recipes using available pantry or fridge ingredients.

The project analyzes pantry items, suggests matching recipes, provides step-by-step cooking instructions, nutritional information, and ingredient substitutions.

This project demonstrates basic AI-style recommendation logic using ingredient matching and recipe generation.

---

# Features

* Pantry-based recipe generation
* Step-by-step cooking instructions
* Nutritional information
* Ingredient substitution suggestions
* Beginner-friendly Python project
* Lightweight and easy to understand

---

# Project Structure

```bash id="t8v3qp"
ai-recipe-generator/
│
├── main.py
├── pantry_items.txt
├── recipes.txt
├── requirements.txt
└── README.md
```

---

# Technologies Used

* Python
* File Handling
* Text Processing
* Recipe Recommendation Logic

---

# Installation

Install required dependencies:

```bash id="n5x2wr"
pip install -r requirements.txt
```

---

# Run the Project

```bash id="v1m8yk"
python main.py
```

---

# Input Data

The application reads pantry ingredients from:

```bash id="j7p4qn"
pantry_items.txt
```

Example:

```txt id="r2x9vm"
rice
egg
bread
```

---

# How It Works

1. Reads pantry or fridge ingredients
2. Matches ingredients with available recipes
3. Generates recipe suggestions
4. Displays cooking steps
5. Shows nutritional information
6. Suggests ingredient substitutions
7. Saves generated recipes into a text file

---

# Example Output

```txt id="k6w1zp"
AI Recipe Generator

Generating Recipes...

Recipe: Vegetable Fried Rice

Steps:
- Boil rice
- Cook vegetables
- Mix rice with vegetables
- Add spices and serve

Nutrition: Calories: 320 | Protein: 8g
Substitution: Use quinoa instead of rice


Recipe: Masala Omelette

Steps:
- Beat eggs
- Add onion and spices
- Cook on pan
- Serve hot

Nutrition: Calories: 180 | Protein: 12g
Substitution: Use tofu instead of egg
```

---

# Core Components

## main.py

Handles:

* Ingredient analysis
* Recipe matching
* Recipe generation
* Nutrition display
* Substitution suggestions

## pantry_items.txt

Stores pantry or fridge ingredients.

## recipes.txt

Stores generated recipe recommendations.

---

# Future Improvements

* Image-based ingredient detection
* OpenAI API integration
* Nutrition calculator
* Voice-based cooking assistant
* Web or mobile application
* Recipe recommendation AI
* Multi-language support

---

# Author

Developed by Summy
