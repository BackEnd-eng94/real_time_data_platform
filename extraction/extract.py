import requests

def extract_todos():
    data = []
    try:
         response = requests.get("https://jsonplaceholder.typicode.com/todos", timeout = 30)
         response.raise_for_status()
         data = response.json()

    except requests.exceptions.Timeout:
         raise 

    return data


