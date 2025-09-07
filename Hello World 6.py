print("我是计算器")
usage_input=input("请输入数字： ")
total = 0
count = 0
while usage_input != "q":
    total += float(usage_input)
    count += 1
    usage_input = input("请输入数字： ")

if count == 0:
    print("result = 0")
else:
    result = total/count
    print(f'计算结束，平均数为：{result}')
