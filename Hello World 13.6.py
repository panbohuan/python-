sandwich_orders = ['aaa','sss','ddd','fff','ggg','pastrami','pastrami','pastrami']
finished_orders = []
orders = input('What sandwich do you like to have tonight?')
offered = True
while offered :
    if orders == 'pastrami':
        while 'pastrami' in sandwich_orders :
            sandwich_orders.remove('pastrami')
        print('Sorry,we have run out of pastrami.'
              '\nFollowing is the available type :')
        print(sandwich_orders)
        orders = input('What sandwich do you like to have tonight?')
        finished_orders.append(orders)
        print(f'You have added a piece of {orders} sandwich!')
        orders = input('Do you want to have anything else?(yes/no)')
        while orders.lower() != 'no':
            orders = input('What do you want to add?')
            if orders.lower() != 'no':
                finished_orders.append(orders)
            elif orders.lower() == 'no':
                offered = False
    else:
        finished_orders.append(orders)
        print(f'You have added a piece of {orders} sandwich!')
        orders = input('Do you want to have anything else?(yes/no)')
        while orders.lower() != 'no':
            orders = input('What do you want to add?')
            if orders.lower() != 'no':
                finished_orders.append(orders)
            elif orders.lower() == 'no':
                offered = False

print(f'\nYour orders are {finished_orders}.\n'
              'Having a good night!')