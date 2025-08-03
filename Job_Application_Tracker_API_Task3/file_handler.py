import json
import os

FILE_NAME = "applications.json"

def load_applications():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            json.dump([], f)
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_applications(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)
