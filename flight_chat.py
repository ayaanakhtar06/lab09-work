
from llm_service import ask_llm
import json
import pandas as pd
import difflib as db
import re

#Run the code and follow the prompts, doesn't function properly though

# def get_formatted_date(date):
#     return(ask_llm("Convert" + date + "to mm/dd/yyyy format. If year not provided, assume " \
#     "2026. Return your response in JSON format with month, day, year keys. Only output the JSON, "
#     "no comments or writing."))

# date = input("what is the date")
# response_string = ask_llm("Convert" + date + "to mm/dd/yyyy format. If year not provided, assume " \
#     "2026. Return your response in JSON format with month, day, year keys. Only output the JSON, "
#     "no comments or writing.")

# print(response_string)
# result_dict = json.loads(response_string)
# #A benefit of using LLM for correcting typos is that it has a wide breadth of knowledge of human 
# #language, and therefore can accurately predit what a typo is trying to say. However, we don't have 
# #control over how it comes to these decisions, and innacuracies can exist. 

# df = pd.read_csv("flights200.csv")
# valid_cities = [df['From'].unique()]

# def get_closest_cities(user_input, city_list):
#     matches= difflib.get_close_matches(user_input, city_list, n=1, cutoff=0.5)
#     if matches:
#         return matches[0]
#     return None

# city = input("where are you leaving from?")
# matched_city = get_closest_cities(city, valid_cities)
# if matched_city:
#     print("Searching for flights on " + response_string + "from" + matched_city)

# # The code seems to be broken up into helpers pretty well
# # The LLM prompts are very specific, and seem unlikely to cause unintended outputs
# # Doesn't have a case for if the program can't find a good match

from llm_service import ask_llm

def find_date(date: str):
    return ask_llm("Assume the year 2026. Print the DD/MM/YYYY format of this date as a string without extraneous text or explanation:" + date)

# def get_month(data:str):
#     dict = json.loads(data)
#     return dict["month"] + '/' + dict["day"] + '/' + dict["year"]

def get_city(city_input: str):
    df = pd.read_csv("flights200.csv")
    city_list = df["From"].tolist()
    closest_match = db.get_close_matches(city_input, city_list, n=1, cutoff = 0.5)
    
    if closest_match:
        return closest_match[0]
    else:
        print("no match found")
        return False

def find_flight(date,  city: str):
    flights = pd.read_csv("flights200.csv")
    if(not get_city(city)):
       print("city not found")
    dep_city = get_city(city)
    dep_date = find_date(date)
    match_city = flights[flights["From"] == dep_city]
    flight = match_city[match_city["Date"] == dep_date]
    if(len(flight) == 0):
        print("flight not found")
        exit
    flightID = str(flight.iloc[0]["Flight"])

    match_object = re.match(r'^([A-Z]{2})(\d+)$', flightID)
    print(match_object.group())
    airlineCode = match_object.group(1)
    flightCode = match_object.group(2)
    airlines = pd.read_csv("airline-codes.csv")
    airline = str(airlines[airlines["abbrev"] == airlineCode].iloc[0]["full"])
    print("How about " + airline + " flight " + flightCode + " to " + str(flight.iloc[0]["To"]))


if __name__ == "__main__":
    date = input("Enter a departure date: ")
    city_input = input("Enter a departure city: ")
    city = get_city(city_input)
    date = find_date(date)
    print("Searching for flights on " + date + " from " + city)
    print(find_flight(date, city))
