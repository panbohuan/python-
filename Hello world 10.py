'''list   的实际运用   邀请球星的聚会'''
guest_list = ['KL','KB','KD']
for guest in guest_list:
    print(f'Welcome to my house! {guest}')

print('KB is at no time')
guest_list[1] = 'CP3'
for guest in guest_list:
    print(f'Welcome to my house! {guest}')

print('Now I have found a bigger table!')
guest_list.insert(0,'AD')
guest_list.insert(2,'JM')
guest_list.append('SC')
print(guest_list)
for guest in guest_list:
    print(f'Welcome to my house! {guest}')

print('Sorry everybody,I can only invite two person to my house.')
while len(guest_list) > 2:
    guest_name = guest_list.pop(-1)
    print(f"Sorry {guest_name},you can't come to my home.")

for lucky_guest in guest_list:
    print(f"{lucky_guest},you are still in the list."
              f"Welcome to my house!")
del guest_list[0]
del guest_list[0]
print(f'{guest_list}\n')


"""练习完成"""



'''list 练习 2    喜爱的pizza'''

pizzas = ['aaa','bbb','ccc','ddd']
for pizza_name in pizzas:
    print(f'{pizza_name.title()}')
    print(f'I like {pizza_name} pizza\n')

print('I really love pizza！')