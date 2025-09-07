"""测试函数"""
def get_formatted_name(firstname,lastname):
    return f"{firstname} {lastname}".title()

print("enter '' at anytime to quit")
while True:
    first = input("Please tell me your firstname :")
    if first == '':
        break
    last = input("Please tell me your lastname :")
    if last == '':
        break
    formatted_name = get_formatted_name(first,last)
    print(formatted_name)
