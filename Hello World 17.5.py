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

'''创建子类'''

class VipUser(User):
    def __init__(self,first_name,last_name):
        super().__init__(first_name,last_name)

user_1 = VipUser('leon','kell')
user_1.greet_user()