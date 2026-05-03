import os
import json

def process_data(data):
    # no type hints, no error handling, just vibes
    result = []
    for item in data:
        if item["type"] == "user":
            result.append(item["name"])
        elif item["type"] == "admin":
            result.append(item["name"].upper())
    return result

def fetch_user(id):
    # hardcoded url lol
    import urllib.request
    url = f"http://api.example.com/users/{id}"
    response = urllib.request.urlopen(url)
    return json.loads(response.read())

def save_to_file(data, filename):
    with open(filename, "w") as f:
        f.write(json.dumps(data))
    # no error handling, no closing, raw dogging it

class UserManager:
    def __init__(self):
        self.users = []
        self.cache = {}

    def add_user(self, user):
        self.users.append(user)
        self.cache[user["id"]] = user  # what if duplicate id? who knows

    def get_user(self, id):
        if id in self.cache:
            return self.cache[id]
        user = fetch_user(id)
        self.add_user(user)
        return user

    def delete_all(self):
        self.users = []
        self.cache = {}  # gc? never heard of her
