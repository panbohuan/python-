code_type = {'tap':'用于缩进',
             'upper':'全部大写',
             'lower':'全部小写',
             'for':'历遍',
             'while':'循环'
             }
for type,meaning in code_type.items() :
    print(f'{type} : {meaning}\n')

cities = {
    'paris':{
        'country':'france',
        'population':'1000000',
        'fact':'romantic'
    },
    'wuhan':{
        'country':'chian',
        'population':'10000000',
        'fact':'beautiful'
    },
    'new york':{
        'country':'USA',
        'population':'10000000',
        'fact':'free'
    }
}
for city,chara in cities.items():
    print(f'Welcome to {city.title()},'
          '\nillustrated bellow are its formation:')
    print(f'\t {city} is belong to {chara["country"].title()},'
          f'\n\thaving {chara["population"]} population,'
          f'\n\tit is a {chara["fact"]} place.\n')

number = int(input("请输入一个数据，让我判断它是否为10的整数倍 ： "))
if number % 10 == 0:
    print(f'{number}是10的整数倍')
else:
    print(f'{number}不是10的整数倍')

prompt = "\nTell me something,and I will repeat it back to you: "
prompt += "\nEnter 'quit' to end the program."
flag = True
while flag:
    message = input(prompt)
    if message != 'quit':
        print(message)
    else:
        flag = False