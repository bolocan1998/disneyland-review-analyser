"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualising information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualisation should be done in the module 'visual'
"""

from process import (read_reviews, count_reviews_by_park,
    rank_nationalities_by_park, most_popular_month_by_park)
from tui import (display_main_menu, display_invalid_choice,
    display_most_reviewed_parks, display_park_ranking_by_nationality,
    display_most_popular_month_by_park)


if __name__ == "__main__":

    title = "Disneyland Review Analyser"
    line = "-" * len(title)
    print(f"{line}\n{title}\n{line}")

    reviews = read_reviews("data/disneyland_reviews.csv")
    print("Finished reading dataset.")
    print(f"Number of rows: {len(reviews)}")

    valid_choices = ["A", "B", "C"]
    while True:
        choice = display_main_menu()
        if choice in valid_choices:
            break
        else:
            display_invalid_choice()
if choice == "A":
    park_counts = count_reviews_by_park(reviews)
    display_most_reviewed_parks(park_counts)

if choice == "B":
    rankings = rank_nationalities_by_park(reviews)
    display_park_ranking_by_nationality(rankings)

if choice == "C":
    results = most_popular_month_by_park(reviews)
    display_most_popular_month_by_park(results)






