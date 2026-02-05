"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""
import csv
def read_reviews(file_path):
    reviews = []

    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            reviews.append(row)

    return reviews

def count_reviews_by_park(reviews, park_key="Branch"):
    """
       Counts how many reviews exist for each park (branch).
       param reviews: list of dict rows from the csv file
       param park_key: column name that contains the park/branch name
       return: list of tuples (park_name, count) sorted by count desc
       """
    counts = {}

    for row in reviews:
        park = row.get(park_key, "").strip()
        if park == "":
            continue

        if park not in counts:
            counts[park] = 0
        counts[park] += 1

    sorted_counts = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )
    return sorted_counts

def rank_nationalities_by_park(reviews, park_key="Branch", nat_key="Reviewer_Location", top_n=10):
    """
    Creates a ranking of reviewer nationalities/locations for each park.

    param reviews: list of dict rows from the csv file
    param park_key: column name for park/branch
    param nat_key: column name for reviewer location/nationality
    param top_n: how many nationalities to return per park
    return: dict where key=park, value=list of (nationality, count) sorted desc
    """
    counts_by_park = {}

    for row in reviews:
        park = row.get(park_key, "").strip()
        nat = row.get(nat_key, "").strip()

        if park == "" or nat == "":
            continue

        if park not in counts_by_park:
            counts_by_park[park] = {}

        if nat not in counts_by_park[park]:
            counts_by_park[park][nat] = 0

        counts_by_park[park][nat] += 1

    rankings = {}
    for park, nat_counts in counts_by_park.items():
        sorted_list = sorted(nat_counts.items(), key=lambda item: item[1], reverse=True)
        rankings[park] = sorted_list[:top_n]

    return rankings

def most_popular_month_by_park(reviews, park_key="Branch", month_key="Year_Month"):
    """
    Finds the most popular month (highest number of reviews) for each park.

    param reviews: list of dict rows from the csv file
    param park_key: column name for park/branch
    param month_key: column name for year-month (e.g. '2019-07')
    return: dict where key=park, value=(most_popular_month, count)
    """

    counts_by_park = {}

    for row in reviews:
        park = row.get(park_key, "").strip()
        month = row.get(month_key, "").strip()

        if park == "" or month == "" or month.lower() == "missing":
            continue

        if park not in counts_by_park:
            counts_by_park[park] = {}

        if month not in counts_by_park[park]:
            counts_by_park[park][month] = 0

        counts_by_park[park][month] += 1


    results = {}
    for park, month_counts in counts_by_park.items():
        # max by count
        best_month, best_count = max(month_counts.items(), key=lambda item: item[1])
        results[park] = (best_month, best_count)

    return results




