from pathlib import Path
import json

def get_stored_username(path):
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None

def get_new_username(path):
    username = input("please input your name here:")
    contents = json.dumps(username)
    path.write_text(contents)
    return username

def get_additional_formation(path):
    user_career = input("please tell me your career")
    dict_user_career = {"career",f"{user_career}"}
    user_hobby = input("please tell me your hobby")
    dict_user_hobby = {"hobby",f"{user_hobby}"}
    contents = json.dumps(dict_user_career and dict_user_hobby)
    path.write_text(contents)
    return dict_user_career and dict_user_hobby

def greet_user():
    path = Path('username.json')
    username = get_stored_username(path)
    if username:
        print(f'Welcome back ! {username}')
    else:
        new_username = get_new_username(path)
        print(f"We'll remember you!{new_username}")
    path = Path('user_addition_formation.json')
    user_addition_formation = get_additional_formation(path)
    print(user_addition_formation)
'''sb代码，老子不改了'''

greet_user()
