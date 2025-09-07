from pathlib import Path
practice_1 = Path('learning_python.txt')
content = practice_1.read_text().strip()
content_2 = content.replace('Python','C')
print(content)

for line in content_2.splitlines():
    '''省略临时变量'''
    print(line)

practice_2 = Path('learning_python.txt')
practice_2.write_text('Hello World')
practice_3 = Path('text_practice.txt')
practice_3.write_text('hello world')
'''利用write_text函数可以在创建新文件的同时写入文本'''

'''练习10.4'''

user_name = input("Hello! What's your name?")
user_name_fil = Path('user_name.txt')
user_name_fil.write_text(user_name)

'''编写一个计算机，练习try/except函数'''
print('please input two number,I will divide them\n')

try:
    while True:
        number_1 = input('the first number')
        if number_1 == '':
            break
        number_2 = input('the second number')
        if number_2 == '':
            break
        result = int(number_1) / int(number_2)
        print(f"result : {result}")
except ValueError:
    print('please input the proper number')
except ZeroDivisionError:
    print("you can't divide by 0")
finally:
    print('calculation completed')
    '''注意，不能在此放入result变量，因为如果输入的是 '' 则变量中缺少值'''


try:
    cat_name = Path('cats_name.txt')
    content_cat = cat_name.read_text(encoding='utf-8')
    print(content_cat)

    dog_name = Path('dogs_name.txt')
    content_dog = dog_name.read_text(encoding='utf-8')
    print(content_dog)
except FileNotFoundError:
    print('Sorry,the file dose not exit')
finally:
    print('\nprint completed')


import json

number = ['1','2','3','4','5','6']
number_fil = Path('number_file.json')     #找到文件，赋给number_fil
contents = json.dumps(number)             #给要处理的文件转为JSON格式
number_fil.write_text(contents)           #利用函数，写入文件







