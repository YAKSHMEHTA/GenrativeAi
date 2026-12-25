from datetime import datetime
import requests

TOOLS = [
    {
        "type":'function',
        "name":'get_current_time',
        "description":"returns current date and time as a formatted string",
        "parameters":{"type":"object","properties":{}},
    },
    {
        "type":'function',
        "name":'get_current_weather',
        "description":"returns current weather for a given city",
        "parameters":{
            "type":"object",
            "properties":{
                "city":{
                    "type":"string",
                    "description":"City to get weather for",
                }
            },
            "required":["city"],
        }
    },
    {
        "type":'function',
        "name":"get_user_city",
        "description":"return the city of user if user does not provide",
        "parameters":{"type":"object","properties":{}}
    }
]


def GET_TIME():
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
    return date

def GET_WEATHER(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    print("response : ",response.text)
    return response.text

def GET_USER_CITY():
    return 'manali'

FUNCTION_MAP = {
    "get_current_weather":GET_WEATHER,
    "get_current_time":GET_TIME,
    "get_user_city":GET_USER_CITY

}