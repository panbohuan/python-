from pathlib import Path
import json
example_json = Path('number_file.json')
contents = example_json.read_text(encoding='utf-8')
numbers = json.loads(contents)
print(numbers)

path = Path('user_name_2.txt')

if path.exists():
    '''仅仅表示文件是否存在，而不是文件中有没有内容'''
    user_name = path.read_text(encoding='utf-8')
    print(f'hello {user_name}')
else:
    user_name = input('please input your name')
    path.write_text(user_name)
    print(f"we'll remember you when you back!{user_name}")


