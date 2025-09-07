for value in range(5):
    print(value)

'''将 数值 转化为 列表'''
number = list(range(100))
print(number)
a = min(number)
b = max(number)
c = sum(number)
print(a)
print(b)
print(c)

square = [value + 3 for value in range(1,10,5)]
print(square)

number_2 = list(range(3,30,3))
print(number_2)
print(number_2[1:20:3])


