def greet_function():
    """打招呼"""
    print('Hello World.\n')
greet_function()

def favorite_book(title):
    print(f'One of my favorite books is {title}.')
favorite_book('Paperboy')

def animal(animal_type,animal_name):
    print(f'\nI have a {animal_type}.'
          f"It's name is {animal_name.title()}.\n")
animal('dog','tim')

def animals(animal_name,animal_type = 'dog'):
    print(f'\nI have a {animal_type}.'
          f"It's name is {animal_name.title()}.\n")
animals('tony')

sandwich_orders = ['aaa','sss','ddd','fff','ggg','pastrami','pastrami','pastrami']
current_sandwich = [sandwich for sandwich in sandwich_orders if sandwich != 'pastrami']  # if 为关键
print(f'{current_sandwich}\n')
'''利用列表推导式解决列表内重复元素问题'''

def formal_name(first_name,last_name,middle_name = None):
    if middle_name :
        user_name = f'{first_name} {middle_name} {last_name}'
        return user_name.title()
    else:

        user_name = f'{first_name} {last_name}'
        return user_name.title()


user_first_name = input('Please tell me your first name:')
user_middle_name = input('Please tell me your middle name:')
user_last_name = input('Please tell me your last name:')

print(f'Your name is {formal_name(user_first_name,
                                  user_middle_name,
                                  user_last_name)}\n')

def make_album(singer_name,album_name,num_songs = None):
    if num_songs :
        albums = {'singer':singer_name,'album':album_name,'number':num_songs}
        return albums
    else:
        albums = {'singer':singer_name,'album':album_name}
        return albums
while True:
    singer_name = input('请输入你想要查询的歌手名：')
    if singer_name == 'quit':
        break
    album_name = input('请输入你想要查询的专辑名：')
    if album_name == 'quit':
        break
    num_songs = input('请输入歌曲数量：')
    if num_songs== 'quit':
        break
    print(make_album(singer_name,album_name,num_songs))


