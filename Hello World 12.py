alien_color = 'green'
if alien_color == 'green':
    print('你消灭了一个绿色的外星人，你得到了 5 分！\n')


usage_name = ['admin','jack','lili','collon','james']

if len(usage_name) == 0:
    print('We need to find some users!')
else:
    for name in usage_name :
        if name != "admin" :
            print(f"Hello {name.title()},thank you for logging in again.\n")
        else:
            print(f"Hello {name.title()},would you like to see a status report?\n")


current_users = ['admin','jack','lili','collan','james']
new_users = ['Admin','James','harden','paul','antony']
current_users_2 = [word.lower() for word in current_users]

for name_new in new_users :
    if name_new.lower() in current_users_2 :
        print('Sorry,you need to change your name.')
    else:
        print(f'{name_new},welcome！')

num_list = list(range(1,10))
print(f'\n{num_list}')
for numbers in num_list:
    if numbers == 1:
        print(f'{numbers}st')
    elif numbers == 2:
        print(f'{numbers}ed')
    elif numbers == 3:
        print(f'{numbers}rd')
    else :
        print(f'{numbers}th')