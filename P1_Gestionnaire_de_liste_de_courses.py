import json
import os
from operator import itemgetter

# Project1: Shopping Manager

shopping_json_file = "P1_shopping.json"


def load_file():
    if os.path.exists(shopping_json_file):
        with open(shopping_json_file, "r+") as f:
            return json.load(f)
    else:
        return {}


def save_file(shopping_dict):
    shopping_save = dict(sorted(shopping_dict.items()))
    with open(shopping_json_file, "w+", encoding="UTF-8") as f:
        json.dump(shopping_save, f, indent=4)


def confirm_y_n(sentence, error_sentence, yes_fontion, no_fonction):
    while True:
        try:
            user_y_n_choice = input(sentence)
            if user_y_n_choice != 'y' and user_y_n_choice != 'n':
                raise ValueError
        except ValueError:
            print(error_sentence)
            continue
        else:
            break

    if user_y_n_choice == 'y':
        yes_fontion()
        
    else:
        no_fonction()

    return
        
        

def n_times(prompt, error_prompt):
    while True:
        try:
            nb_times = int(input(f"\n{prompt}"))
            if nb_times <= 0:
                raise ValueError
        except ValueError:
            print(f"\n{error_prompt}")
            continue
        else:
            return nb_times


def ask_list_name(prompt, error_prompt):
    while True:
        try:
            list_name = input(f"\n{prompt}").capitalize().strip()
            if list_name == "":
                raise ValueError
        except ValueError:
            print(f"\n{error_prompt}")
            continue
        else:
            return list_name
        

def ask_item_name(shopping_dict, items_list_name):
    add_item_counter = 1
    while True:
        try:
            item_name = input(f"Enter an item({add_item_counter}) name: ").lower()
            if item_name == "":
                raise ValueError
            add_item_counter += 1
        except ValueError:
            print("ERROR: Please enter an item name !!")
            continue
        else:
            break

    return item_name





def match_choice(prompt, match_dict):

    for i,j in match_dict.items():
        print(f"{i}: {j}")

    while True:
        try:
            user_choice = int(input(f"\n{prompt}"))
            if user_choice not in match_dict:
                raise ValueError
        except ValueError:
            print("\nERROR: Please pick your choice in the list above !!")
            continue
        else:
            return user_choice

    

# -----------------------------------------------------------------------------------------------

def AddShoppingList():
    print("\n", "-"*80)
    welcome = "Add shopping list"
    print(f"\n {welcome:-^60}")

    shopping_dict = load_file()

    nb_add_list = n_times("How many list do you want to add: ", "ERROR: Your entry isn't superior than 0 !!")

    for x in range(nb_add_list):
        # nom de la list
        add_list_name = ask_list_name("Enter a shopping list name: ", "ERROR: Please enter a good list name !!")

        if add_list_name in shopping_dict:
            print("This list exist, you can't add a new list with this name !!")

            # choix de l'utilisateur
            user_return_list_menu_choice = match_choice("What is your choice: ",{1: "Add another list", 2: "Return to the menu"})

            match user_return_list_menu_choice:

                case 1:
                    AddShoppingList()
                    return
                    
                case 2:
                    menu()
                    return
                    
        else:
            shopping_dict.update({add_list_name: {}})
    save_file(shopping_dict)

    print("Your list(s) is/are added successfully !!")
    menu()




def AddShoppingItems():
    print("\n", "-"*80)
    welcome = "Add shopping item"
    print(f"\n {welcome:-^80}")

    shopping_dict = load_file()

    nb_add_items = n_times("How many items do you want to add?: ", "ERROR: Please enter a number superior than 0 !!")

    # nom de la list
    add_items_list_name = ask_list_name("Enter a list name to enter some items: ", "ERROR: Enter a valid list name !!")

    if add_items_list_name not in shopping_dict:
        print(f"This the {add_items_list_name} list doesn't exist !!")

        confirm_y_n(
            "Do you want to create this list? Yes(y) or No(n):    ", 
            "ERROR: Please just enter yes(y) or no(n)", 
            AddShoppingList, 
            menu
            )
            
    else:
        for x in range(nb_add_items):
            add_item_name = ask_item_name(shopping_dict, add_items_list_name)

            while True:
                try:
                    item_count = int(input(f"Enter {add_item_name} count: "))
                    item_price = int(input(f"Enter {add_item_name} Price: "))
                    
                    if item_count <= 0 or item_price <= 0:
                        raise ValueError
                except ValueError:
                    print("\nERROR: Please enter item count and item price superior than 0 !!")
                    continue
                else:
                    total_price = item_count*item_price
                    break

            if add_item_name in shopping_dict[add_items_list_name]:
                print(f"This article '{add_item_name}' EXIST in the list !!")
                confirm_y_n(
                "Do you want to add new items? Yes(y) or No(n):    ", 
                "ERROR: Please just enter yes(y) or no(n)", 
                AddShoppingItems, 
                menu)

            shopping_dict[add_items_list_name].update({add_item_name: {"Price": item_price, "Count": item_count, "Total Price": total_price}})

    save_file(shopping_dict)
    print("\nYour Item(s) is/are added successfully !!\n\n")

    confirm_y_n(
        "Do you want to add new items? Yes(y) or No(n):    ", 
        "ERROR: Please just enter yes(y) or no(n)", 
        AddShoppingItems, 
        menu
    )



def AddShoppingListItem():
    print("\n", "-"*80)
    welcome = "Add shopping list or item"
    print(f"\n {welcome:-^80}")

    add_dict = {
        1: "Add new shopping List",
        2: "Add new shopping Item"    
    }

    # choix de l'utilisateur
    user_add_choice = match_choice("Enter your choice: ",add_dict)

    match user_add_choice:

        case 1:
            AddShoppingList()
            return

        case 2:
            AddShoppingItems()
            return


def DeleteShoppingList():
    print("\n", "-"*80)
    welcome = "Delete shopping list"
    print(f"\n {welcome:-^80}")

    shopping_dict = load_file()
    nb_delete_list = n_times("\nHow many list do you want to delete: ", "\nERROR: Enter a valid number superior than 0!!")

    for x in range(nb_delete_list):
        
        # nom de la list
        delete_list_name = ask_list_name("\nEnter a list name do you want to delete: ", "\nERROR: Enter a valid list name !!")

        if delete_list_name not in shopping_dict:
            print(f"\nThis the {delete_list_name} list doesn't exist !!\n\n")

            confirm_y_n(
                "Do you want to create this list? Yes(y) or No(n):    ", 
                "ERROR: Please just enter yes(y) or no(n)", 
                AddShoppingList, 
                menu
            )

        else:
            shopping_dict.pop(delete_list_name)
            save_file(shopping_dict)

    print("\nThis list(s) is/are deleted succesfully !!\n\n")
    menu()




def DeleteShoppingItems():
    print("\n", "-"*80)
    welcome = "Delete shopping item"
    print(f"\n {welcome:-^80}")

    shopping_dict = load_file()

    delete_item_dict = {
        1: "Clear the list",
        2: "Delete some items"
    }

    # choix de l'utilisateur
    delete_item_choice = match_choice("\nEnter your choice here: ",delete_item_dict)

    match delete_item_choice:

        case 1:
            # nom de la list
            delete_item_list_name = ask_list_name("\nEnter a list name: ", "\nERROR: Enter a valid list name !!")

            shopping_dict[delete_item_list_name].clear()
            save_file(shopping_dict)

            print("\n\t\tYour list was be cleared !!\n\n")
            
            
        case 2:
            nb_delete_item = n_times("\nHow many item do you want to delete?: ", "\nERROR: Enter a valid number superior than 0!!")

            # nom de la list
            delete_item_list_name = ask_list_name("\nEnter a list name: ", "\nERROR: Enter a valid list name !!")

            if delete_item_list_name not in shopping_dict:
                    print(f"\nThis the {delete_item_list_name} list doesn't exist !!\n")

                    confirm_y_n(
                        "Do you want to create this list? Yes(y) or No(n):    ", 
                        "ERROR: Please just enter yes(y) or no(n)", 
                        AddShoppingList, 
                        menu
                    )
                            
            else:
                for x in range(nb_delete_item):   

                    # nom de la list
                    delete_item_name = ask_item_name("\nEnter an item name: ", "\nERROR: Enter a valid list name !!")

                    if delete_item_name not in shopping_dict[delete_item_list_name]:
                        print(f"\nThe item {delete_item_name} doesn't excist !!\n\n")
                        menu()
                        return
                        
                    shopping_dict[delete_item_list_name].pop(delete_item_name)
                save_file(shopping_dict)

    print("\n\t\tYour item(s) was/were deleted successufly !!\n\n")
    menu()



def DeleteShoppingListItem():
    print("\n", "-"*80)
    welcome = "Delete shopping list or item"
    print(f"\n {welcome:-^80}")

    delete_dict = {
        1: "Delete any List",
        2: "Delete any Items"
    }

    # choix de l'utilisateur
    user_delete_choice = match_choice("\nEnter your choice : ",delete_dict)

    match user_delete_choice:

        case 1:
            DeleteShoppingList()
            return
        
        case 2:
            DeleteShoppingItems()
            return



def DisplayShoppingListItem():
    print("\n", "-"*80)
    welcome = "Display shopping list or item"
    print(f"\n {welcome:-^80}")

    shopping_dict = load_file()

    display_dict = {
        1: "Display all lists",
        2: "Display a Specific list"
    }

    # choix de l'utilisateur
    user_display_choice = match_choice("\nEnter your choice : ",display_dict)

    match user_display_choice:

        case 1:
            print("\n\t======= Printing All Shopping lists =======")
            for list_name in shopping_dict:
                counter = 1
                print(f"\n\t====== {list_name} ======")
                for items in shopping_dict[list_name]:
                    print(f"\t\t {counter} -----> {items}")
                    counter += 1
                
        case 2:

            # nom de la list
            display_list_name = ask_list_name("\nEnter a list name: ", "\nERROR: Enter a valid list name !!")

            if display_list_name not in shopping_dict:
                print(f"\nThis the {display_list_name} list doesn't exist !!\n\n")

                confirm_y_n(
                    "Do you want to create this list? Yes(y) or No(n):    ", 
                    "ERROR: Please just enter yes(y) or no(n)", 
                    AddShoppingList, 
                    menu
                )

            else:
                counter = 1
                print(f"\n\t======= {display_list_name} =======")
                for items in shopping_dict[display_list_name]:
                    print(f"\t\t {counter} -----> {items}")
                    counter += 1

    menu()



def menu():
    while True:
        print("-" * 80)
        welcome = "Welcome in the Shopping Manager menu"
        print(f" {welcome:-^80}")

        menu_dict = {
            1: "Add Shopping list/items",
            2: "Delete Shopping list/items",
            3: "Display Shopping list/items",
            4: "Leave"
        }

        for i, j in menu_dict.items():
            print(f"{i}: {j}")

        
        try:
            user_menu_choice = int(input("\nEnter your choice here: "))
            if user_menu_choice not in menu_dict:
                raise ValueError
        except ValueError:
            print("\n\nERROR (Invalid Choice): Pick your choice int the list above !!")
            continue
        else:
            if user_menu_choice == 1:
                AddShoppingListItem()

            elif user_menu_choice == 2 :
                DeleteShoppingListItem()

            elif user_menu_choice == 3:
                DisplayShoppingListItem()

            elif user_menu_choice == 4:
                print("\nGoodbye and look forward to see you again !!\n\n")
                break
        


if __name__ == '__main__':
    menu()
        