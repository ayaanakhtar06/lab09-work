# To run the code, just run the file.
# Everything should be within methods

import json
import pandas as pd
import difflib as db

from llm_service import ask_llm

def find_date(date: str):
    return ask_llm("Assume the year 2026. Print the MM/DD/YYYY format of this date as a JSON string for a dictionary with month, day, and year keys without extraneous text or explanation:" + date)

def get_month(data:str):
    dict = json.loads(data)
    return dict["month"] + '/' + dict["day"] + '/' + dict["year"]

def get_city(city_input: str):
    df = pd.read_csv("flights200.csv")
    city_list = df["From"].tolist()
    closest_match = db.get_close_matches(city_input, city_list, n=1, cutoff = 0.5)
    
    if closest_match:
        return closest_match[0]
    else:
        print("no match found")

if __name__ == "__main__":
    date = input("Enter a departure date: ")
    city_input = input("Enter a departure city: ")
    print("Searching for flights on " + get_month(find_date(date)) + " from " + get_city(city_input))
