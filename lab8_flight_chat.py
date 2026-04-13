
from llm_service import ask_llm
import json
import pandas as pd
import difflib

#Run the code and follow the prompts, doesn't function properly though

def get_formatted_date(date):
    return(ask_llm("Convert" + date + "to mm/dd/yyyy format. If year not provided, assume " \
    "2026. Return your response in JSON format with month, day, year keys. Only output the JSON, "
    "no comments or writing."))

date = input("what is the date")
response_string = ask_llm("Convert" + date + "to mm/dd/yyyy format. If year not provided, assume " \
    "2026. Return your response in JSON format with month, day, year keys. Only output the JSON, "
    "no comments or writing.")

print(response_string)
result_dict = json.loads(response_string)
#A benefit of using LLM for correcting typos is that it has a wide breadth of knowledge of human 
#language, and therefore can accurately predit what a typo is trying to say. However, we don't have 
#control over how it comes to these decisions, and innacuracies can exist. 

df = pd.read_csv("flights200.csv")
valid_cities = [df['From'].unique()]

def get_closest_cities(user_input, city_list):
    matches= difflib.get_close_matches(user_input, city_list, n=1, cutoff=0.5)
    if matches:
        return matches[0]
    return None

city = input("where are you leaving from?")
matched_city = get_closest_cities(city, valid_cities)
if matched_city:
    print("Searching for flights on " + response_string + "from" + matched_city)