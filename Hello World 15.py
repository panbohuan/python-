user_toppings = []
def topping_function(toppings):
    if topping != '':
        user_toppings.append(topping)
        print(f'你添加了{topping}')

while True:
    topping = input('请输入您想添加的食材：')
    topping_function(topping)
    if topping == '':
        break
print(f'你添加了以下材料：')
for user_topping in user_toppings:
    print(f'-{user_topping}')

args = {}
user_firstname = input("What's your firstname?")
user_lastname = input("What's your lastname?")
while True:
        keys = input('Do you have any information need add?')
        if keys == '':
            break
        else:
            values = input('describe it')
            args[keys] = values

if not args :       #当字典为空时
    user_infor = (f"Your name is {user_firstname.title()} "
                        f"{user_lastname.title()}")
    print(user_infor)
else:
    user_infor = (f"Your name is {user_firstname.title()} "
                        f"{user_lastname.title()}"
                        )
    print(user_infor)
    for key,value in args.items():
            print(f"your {key} is {value}")

def make_car(makers,model_types,**car_infor):
    car_infor["maker"] = makers
    car_infor["model_type"] = model_types
    return car_infor

car = make_car('subaru','outback',color = 'blue',tow_package = True)
print(car)

def user_infor(first,last,**added_infor):
    added_infor['first_name'] = first.title()
    added_infor['last_name'] = last.title()
    return added_infor
user_profile = user_infor('leon','kell',location='doctor')
print(user_profile)