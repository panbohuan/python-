class Restaurant:
    def __init__(self,restaurant_name,cuisine_type):
        self.name = restaurant_name.capitalize()
        self.cuisine = cuisine_type
        self.visit_number = 0

    def describe_restaurant(self):
        print(f"The restaurant's name is {self.name}")
        print(f"It's cuisine type is {self.cuisine}")

    def open_restaurant(self):
        print(f'{self.name} is opening')

    def number_served(self,visit_number):
        self.visit_number = visit_number     # 记得改变属性
        print(f'This restaurant have served {visit_number} people\n')

    def increment_number_served(self,increase_number):
        self.visit_number += increase_number
        print(self.visit_number)

restaurant_1 = Restaurant('leon','spicy')
restaurant_1.open_restaurant()
restaurant_1.describe_restaurant()
restaurant_1.number_served(2020)
restaurant_1.increment_number_served(900)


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

user_1 = User('leon','kell')
user_1.describe_user()
user_1.greet_user()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.reset_login_attempts()


