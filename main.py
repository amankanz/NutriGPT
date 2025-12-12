import requests
import datetime as dt
import os

GENDER = "male"
WEIGHT_KG = 95
HEIGHT_CM = 190
AGE = 27

USERNAME = os.environ["USERNAME"]
PROJECTNAME = os.environ["PROJECTNAME"]
SHEETNAME = os.environ["SHEETNAME"]
APP_ID = os.environ["APP_ID"]
API_KEY = os.environ["API_KEY"]
SHEETY_TOKEN = os.environ["SHEETY_TOKEN"]
NUTRITION_ENDPOINT ="https://app.100daysofpython.dev"

SHEETY_ENDPOINT = f"https://api.sheety.co/{USERNAME}/{PROJECTNAME}/{SHEETNAME}"

server_online = False

exercise_text = input("Tell me which exercises you did: ")

headers = {
    "Content-Type": "application/json",
    "x-app-id": APP_ID,
    "x-app-key":API_KEY
}
sheety_headers = {
"Authorization": SHEETY_TOKEN
}

exercise_params = {
  "query": exercise_text,
  "weight_kg": WEIGHT_KG,
  "height_cm": HEIGHT_CM,
  "age": AGE,
  "gender": GENDER
}

exercise_endpoint = f"{NUTRITION_ENDPOINT}/v1/nutrition/natural/exercise"

# Check server status
SERVER_STATUS_ENDPOINT = f"{NUTRITION_ENDPOINT}/healthz"

response = requests.get(url=SERVER_STATUS_ENDPOINT)
server_status = response.status_code

if server_status == 200:
    server_online = True

exercise_params["query"]=exercise_text

if server_online:
    # Record an exercise
    response = requests.post(url=exercise_endpoint, json=exercise_params, headers=headers)
    response.raise_for_status()
    data = response.json()
    print(data["exercises"])

    response = requests.get(url=SHEETY_ENDPOINT, headers=sheety_headers)
    data2 = response.json()
    print(data2)

    today = dt.datetime.now()
    today_date = today.strftime("%d/%m/%Y")
    today_time = today.strftime("%H:%M:%S")


    duration_min = data["exercises"][0]["duration_min"]
    print(duration_min)
    nf_calories = data["exercises"][0]["nf_calories"]
    name = data["exercises"][0]["name"]
    try:
        next_id_row = data2["workouts"][0]["id"] + 1
    except IndexError:
        next_id_row = 2

    # Record workout in Sheety
    workout_param = {
        "workout": {
            "date": today_date,
            "time": today_time,
            "exercise": name,
            "duration": duration_min,
            "calories": nf_calories,
            "id": next_id_row
        }
    }

    response = requests.post(url=SHEETY_ENDPOINT, json=workout_param, headers=sheety_headers)
    print(response.text)

else:
    print("Invalid input!")
    print("""
    Character limit: Maximum 50 characters
    Not Supported activities:
    """)


