import json
import os



DATA_FOLDER = "data"


def initialize_file(file_name):

    os.makedirs(DATA_FOLDER, exist_ok=True)

    file_path = os.path.join(DATA_FOLDER, file_name)

    if not os.path.exists(file_path):
        with open(file_path, "w") as file:
            json.dump([], file)

    return file_path

def load_file(file_name):

    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    
def save_file(file_name, data_to_store):
    with open(file_name, "w") as file:
        json.dump(data_to_store, file, indent = 4)

