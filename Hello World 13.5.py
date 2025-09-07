sandwich_orders = ['aaa','sss','ddd','fff','ggg']
finished_sandwiches = []
for sandwich in sandwich_orders :
    print(f'I made your {sandwich} sandwiches.')

while sandwich_orders :
    finished_sandwich = sandwich_orders.pop()
    finished_sandwiches.append(finished_sandwich)

print(f'\n I have made your {finished_sandwiches} sandwich.\n')

sandwich_orders = ['aaa','sss','ddd','fff','ggg','pastrami','pastrami','pastrami']
orders = input('What topping do you like to have tonight?')
if orders == 'pastrami':
    while 'pastrami' in sandwich_orders :
        sandwich_orders.remove('pastrami')
    print('Sorry,we have run out of pastrami.')

