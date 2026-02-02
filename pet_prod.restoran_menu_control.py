menu = {
    'caprese_salat': ['mozzarella','tomatoes','basil','olive oil','balsamic'],
    'carbonara_classic' : ['spaghetti','guanciale','peperoni','romano_cheese','eggs','olive oil'],
    'risotto_mushroom' : ['rice', 'mushroom','white wine','garlic','butter','parmesan'],
    'bistecca_florentine' : ['t-bone_steak','rosemary','garlic','sea salt'],
    'tiramisu' : ['espresso','mascarpone cream','cocoa']
}

def add_dish():
        dish_name = input("Please enter your dish name: ").lower().strip()
        if dish_name not in menu:
            menu[dish_name] = []
            print("dish added")
        else:
            print("Dish already exists.")

def add_ingredients_to_dish():
    dish_name = input("Please enter your dish name: ").lower()
    if dish_name in menu:
        ingredients = input("Please enter ingredients: ").lower().split(',')
        ingredients = [i.strip() for i in ingredients]
        menu[dish_name].extend(ingredients)
        print("Ingredients added.")
    else:
        print("Dish not found.")

def remove_dish():
    remove_dish = input("Please enter your dish name: ").lower()
    if remove_dish in menu:
        del menu[remove_dish]
        print("Dish removed.")
    else:
        print("Dish not found.")


def remove_ingredient_from_dish():
    dish_name = input("Enter dish name: ").lower()
    if dish_name in menu:
        ingredient = input("Enter ingredient to remove: ").lower().strip()
        if ingredient in menu[dish_name]:
            menu[dish_name].remove(ingredient)
            print("Ingredient removed.")
        else:
            print("Ingredient not in dish.")
    else:
        print("Dish not found.")


def missing_products():
    all_ingredients = set()
    for ingredient in menu.values():
        all_ingredients.update(ingredient)
    miss_p = set()

    while True:
        user_ingredients = input("Please enter your ingredients: ")
        if user_ingredients in all_ingredients:
            action = input("Please enter your action(add/remove): ")
            if action == "add":
                miss_p.add(user_ingredients)
            if action == "remove":
                miss_p.discard(user_ingredients)
            if not miss_p:
                print("you can cook all dishes")
            print(miss_p)

            for dish_name, dish_ingredients in menu.items():
                if set(dish_ingredients) & miss_p:
                    print("is missing:", dish_name)


def show_menu():
    if not menu:
        print("Menu is empty.")
    else:
        print("\n--- MENU ---")
        for dish, ingredients in menu.items():
            print(f"{dish}: {', '.join(ingredients)}")
    print()

while True:
    action = input(
        "Choose action:\n"
        "1 - Add dish\n"
        "2 - Add ingredient to dish\n"
        "3 - Remove dish\n"
        "4 - Remove ingredient from dish\n"
        "5 - Show menu\n"
        "6 - Exit\n"
    )

    if action == "1":
        add_dish()
    elif action == "2":
        add_ingredients_to_dish()
    elif action == "3":
        remove_dish()
    elif action == "4":
        remove_ingredient_from_dish()
    elif action == "5":
        show_menu()
    elif action == "6":
        print("Goodbye!")
        break
    else:
        print("Unknown command.\n")


