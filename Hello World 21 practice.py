from pathlib import Path
import json

favorite_num = input('Which number do you like best?')
path = Path('favorite_num.json')
contents = json.dumps(favorite_num)
path.write_text(favorite_num)
user_fav_num = path.read_text(encoding='gbk')
if user_fav_num:
    print(f"I know your favorite number!It's {user_fav_num}")
else:
    print("please input your favorite number")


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

def greet_user():
    path = Path('username.json')
    username = get_stored_username(path)
    if username:
        print(f'Welcome back ! {username}')
    else:
        new_username = get_new_username(path)
        print(f"We'll remember you!{new_username}")
