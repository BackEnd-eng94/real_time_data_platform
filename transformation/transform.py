def transform_todos(data):
    transformed_data = []

    for x in data:
        record = { "id": x["id"],

                  "title": x["title"],

                  "completed": x["completed"]

        }

        transformed_data.append(record)


    return transformed_data 
