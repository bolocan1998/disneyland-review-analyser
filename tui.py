"""
TUI is short for Text-User Interface. This module is responsible for communicating with the user.
The functions in this module will display information to the user and/or retrieve a response from the user.
Each function in this module should utilise any parameters and perform user input/output.
A function may also need to format and/or structure a response e.g. return a list, tuple, etc.
Any errors or invalid inputs should be handled appropriately.
Please note that you do not need to read the data file or perform any other such processing in this module.
"""
def display_main_menu():
    print("Please enter one of the following options:")
    print("[A] Most reviewed Parks")
    print("[B] Park Ranking by Nationality")
    print("[C] Most Popular Month by Park")
    choice = input("> ").strip().upper()
    return choice

def display_invalid_choice():
    print("Invalid option selected. Please try again.")

def display_most_reviewed_parks(park_counts):
    print("\nMost reviewed parks:")
    for park, count in park_counts:
        print(f"{park}: {count}")

def display_park_ranking_by_nationality(rankings):
    print("\nPark ranking by nationality (top results):")

    for park, nat_list in rankings.items():
        print(f"\n{park}")
        for nat, count in nat_list:
            print(f"  {nat}: {count}")

def display_most_popular_month_by_park(results):
    print("\nMost popular month by park:")

    for park, (month, count) in results.items():
        print(f"{park}: {month} ({count} reviews)")


