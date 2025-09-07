class Restaurant:
    def __init__(self,restaurant_name,cuisine_type):
        self.name = restaurant_name.capitalize()
        self.cuisine = cuisine_type

    def describe_restaurant(self):
        print(f"The restaurant's name is {self.name}")
        print(f"It's cuisine type is {self.cuisine}")

    def open_restaurant(self):
        print(f'{self.name} is opening')


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name,cuisine_type)
        self.flavors_list = ['aaa', 'sss', 'ddd', 'fff']

    def flavors_show(self):
        print('Flavors listed below are affordable')
        for flavor in self.flavors_list:
            print(f'--{flavor}')


ice_cream_stand_1 = IceCreamStand('leon','ice_cream')
ice_cream_stand_1.open_restaurant()
ice_cream_stand_1.flavors_show()


'''9.7练习 管理员'''

class User:
    def __init__(self,first_name,last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.login_attempts = 0

    def describe_user(self):
        ful_name = f"{self.first_name} {self.last_name}".title()
        print(ful_name)

    def greet_user(self):
        ful_name = f"{self.first_name} {self.last_name}".title()
        print(f'Hello,{ful_name}')

    def increment_login_attempts(self):
        self.login_attempts += 1
        print(self.login_attempts)

    def reset_login_attempts(self):
        self.login_attempts = 0
        print(self.login_attempts)

class Admin(User):
    def __init__(self,first_name,last_name):
        super().__init__(first_name,last_name)
        self.privilege = Privileges()        #将实例作为属性

class Privileges:
    def __init__(self):
        self.privileges = ['can add post', 'can delete post', 'can ban user']

    def show_privileges(self):
        print('As a manager,you have those power')
        for privilege in self.privileges:
            print(f'--{privilege}')

admin_1 = Admin('leon','kell')
admin_1.privilege.show_privileges()