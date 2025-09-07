myScore=50
if myScore < 60:
    print("挂科了")
    print(f"你的分数是{myScore}")


todayDate=20210121
if todayDate==20210121:
    print("""
昨天是2021年1月20日
今天是2021年1月21日
明天是2021年1月22日""")


tonyAge = 12
kevinAge = 11
if tonyAge < kevinAge:
    print("kevin")
else :
    print("tony")

user_weight = float(input("请输入您的体重(单位:kg)："))
user_height = float(input("请输入您的身高(单位:m):"))
user_BMI =user_weight /(user_height)**2
print("您的BMI值为:"+str(user_BMI))
