user_weight = float(input("请输入您的体重(单位:kg)："))
user_height = float(input("请输入您的身高(单位:m):"))
user_BMI =user_weight /(user_height)**2
gender=input("您的性别是(男/女）：")
if gender=="男":
    print("先生您好！")
else:
    print("女士您好！")
print("您的BMI值为:"+str(user_BMI))

number_dict= {"1": "11111", "2": "22222", "3": "33333"}
print(len(number_dict))




number_dict= {"1": "11111", "2": "22222", "3": "33333"}
quest=input("请输入您想要查询的数字：")
if quest in number_dict:
    print("您查找的"+quest+"内容如下")
    print(number_dict[quest])
else:
    print("您查询的流行语暂未收录。")