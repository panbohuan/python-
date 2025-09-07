topping_list = []
while True:
    topping = input("请输入您要添加的配料：")

    if topping == "quit":
         break
    else:
        print(f'你添加了一份{topping}')
        topping_list.append(f"{topping}")
        continue
print("您已经添加了以下配料：\n"
      f"\t{topping_list} ")


topping = input("请输入您想要添加的配料:")
topping_list = []
while topping != "quit":
    if topping == "quit":
        break
    else:
        print(f'你添加了一份{topping}')
        topping_list.append(f"{topping}")
        topping = input("请输入您想要添加的配料:")
print("您已经添加了以下配料:\n"
f"\t{topping_list} ")