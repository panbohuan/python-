from pathlib import Path
import json

def get_store_name(path):
    if path.exists:
        contents = path.read_text()
        user_name = json.loads(contents)
        return user_name
    else:
        return None

def get_new_user():
    user_name = input("what's your name?")
    content_user_name = json.dumps(user_name)
    new_user_name = Path('user_name_3')
    new_user_name.write_text(content_user_name)

def greet_user():
    try:
        path_user_name = Path('user_name_3')
        user_name = get_store_name(path_user_name)
        if user_name:
            print(f'hello {user_name}')
        else:
            print("please input your name")
    except FileNotFoundError:
        pass

get_new_user()
greet_user()

