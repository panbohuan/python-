lottery = [1,2,3,4,5,6,7,8,9,10,'a','b','c','d']
from random import choice
user_lotteries = []
while True:
    lottery_number = str(choice(lottery))
    user_lotteries.append(lottery_number)
    if len(user_lotteries) == 4:
        print('your lottery number is')
        for user_lottery in user_lotteries:
            print(f'{user_lottery}')
        break


with open('pi_digits.txt') as file:
    print(file.read())  # 应该输出π的小数