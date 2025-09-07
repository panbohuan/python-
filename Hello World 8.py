name = "ada ADA adA aDa"
print(name.title())
print(name.upper())
print(name.lower())

first_name = "leon"
last_name = "kell"
name = f"{first_name} {last_name}"
print(name.title())
print(f'Hello! {name.title()}')

example = "      name "
print(example.strip())
print(example)

# removeprefix.() 为删除前缀

for i in range(3):
    print(i)      # 循环体缩进
    if i == 1:
        print("中间值")  # 嵌套缩进

total,count = 0,0 # 同时赋值
print(total)
print(count)