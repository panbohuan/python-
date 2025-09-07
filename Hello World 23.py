from pathlib import Path
import json

def get_user_infor():
    path = Path('user_infor.json')
    if path.exists():
        return json.loads(path.read_text())
    else:                # 活用字典很重要
        data = {
            "name" : input("NAME:"),
            "career" : input("CAREER:"),
            "hobby" : input("HOBBY:")
        }
        path.write_text(json.dumps(data))    # 别忘记写入文件
        return data

def greet_user():
    user = get_user_infor()
    if not f"{user['name']}":
        print('Hello new user,please complete your information')
    else:
        print(f"Welcome back! {user['name']}"
                        f",CAREER : {user['career']},HOBBY : {user['hobby']}")

greet_user()
