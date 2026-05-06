import os
import requests
from dotenv import load_dotenv

#This line raeds your .env file----vip , reads FILE
load_dotenv()

#This line fetches value by name---FETCHES VALUE BY NAME IN ABOVE FETCHED FILE
# my_name = os.getenv("MY_NAME")
# print("My name is :" , my_name)

# Simulating how a real API call with headers looks
headers = {
  "Content-Type": "application/json", # I'm sending JSON
  "Accept": "application/json"  
}

response =  requests.get("https://opentdb.com/api.php?amount=4" , 
                          headers=headers)

if response.status_code == 200:
  data = response.json()
  results = data["results"]
  if len(results) == 0:
    print("No data returned!")
  else:
    for item in results:
      print("Q:" , item["question"])
      print("A:" , item["correct_answer"])
      print("---------")
else :
  print("Something went wrong:", response.status_code)      
