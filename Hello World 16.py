"""创建类的练习"""

class Dog :
    def __init__(self,name,age):
        self.name = name.capitalize()   # 利用capitalize让变量大写
        self.age = age
        """初始化属性"""
    def sit(self):
        print(f'My dog {self.name},age {self.age},is sitting now!')

my_dog = Dog('tim','4')
print(f'{my_dog.name}')
print(f'{my_dog.age}')
my_dog.sit()

class Restaurant:
    def __init__(self,restaurant_name,cuisine_type):
        self.name = restaurant_name.capitalize()
        self.cuisine = cuisine_type

    def describe_restaurant(self):
        print(f"The restaurant's name is {self.name}")
        print(f"It's cuisine type is {self.cuisine}")

    def open_restaurant(self):
        print(f'{self.name} is opening')

restaurant_1 = Restaurant("hanna","spicy")
restaurant_1.describe_restaurant()
restaurant_1.open_restaurant()

restaurant_2 = Restaurant('reason','spicy')
restaurant_3 = Restaurant('leon','spicy')
restaurant_2.describe_restaurant()
restaurant_3.describe_restaurant()

class Car:
    """一次模拟汽车的简单尝试"""
    def __init__(self,make,model,year):
        """"初始化描述汽车的属性"""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0    #  设置默认值

    def get_descriptive_name(self):
        """返回格式规范的描述性信息"""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def update_odometer(self,mileage):        #    利用方法赖修改属性
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print(
                '你不能回调里程'
            )

my_new_car = Car('audi','a4',2024)
print(my_new_car.get_descriptive_name())

my_new_car.odometer_reading = 23    #  直接修改属性的值
print(my_new_car.odometer_reading)
my_new_car.update_odometer(75)
print(my_new_car.odometer_reading)
my_new_car.update_odometer(80)
print(my_new_car.odometer_reading)
