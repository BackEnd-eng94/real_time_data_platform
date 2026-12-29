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


def incremental_extraction(current_data_set):
     data = []
     try:
          response = requests.get("https://jsonplaceholder.typicode.com/todos", timeout = 30)
          response.raise_for_status()
          data = response.json()

     except requests.exceptions.Timeout:
          raise


     incremental_data = []
     id_exists = False  # If x["id"] from data exists in current_data_set True otherwise False
     for x in data:

          if x in current_data_set:
               id_exists = True       # If x is in the current_data_set, mark its id_exist as True and continue for the other values of x in data
               continue
          
          id_exists = False  # Resetting the binary to false that allows to check for all x in data
          for y in current_data_set:
               if x["id"] == y["id"] or id_exists == True : # If the value of the "id" key matches for x in data and for y in current_data_set OR id_exists = True
                    id_exists = True   # If the id_exists already, my algorithm marks id_exists as True                                              
                    break             # And 

               elif x["id"] != y["id"] and id_exists == False: # Else if the x["id"] doesnt match with y["id"] AND id_exists is False
                    continue     # Continue within the loop so that I can flag x["id"] with id_exists for ALL values of y within the current_data_set
                                 # The element x that survives the loop with the boolean id_exists = False gets appended.
          
          if not id_exists:      # My final gate, the only way through is if id_exists = False
               incremental_data.append(x)
               id_exists = True

     if incremental_data is not None:
          return incremental_data
     else:
          return None


          