print("hello\nworld")
print("hello\nworld")
greet_English= "hi"+" everybody"
print(greet_English+" 李华")
print(greet_English+" hello world")
# hello world
result=2**5
print(result)
print("hello"[3])

#运算与转换
usage_weight=float(input("您的体重:"))
usage_height=float(input("您的身高:"))
BMI=usage_weight/usage_height**2
print("您的BMI值为："+str(BMI))

# 条件运算
mood_index=int(input("对象今天的心情指数是："))
if mood_index>=80:
    print("恭喜！你今天可以打游戏")
    print("^_^")
else:
    print("恐怕今天不行")