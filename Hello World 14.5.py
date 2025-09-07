unprinted_designs = ['phone case','robot pendant','dodecahedron']
completed_models = []

def printing_model():
    while unprinted_designs:
        unprinted_design = unprinted_designs.pop(0)
        print(f'{unprinted_design} is being printed.')
        completed_models.append(unprinted_design)

def result_showing():
    print('The unprinted designs:')
    print(unprinted_designs)
    print('The completed models:')
    print(completed_models)

printing_model()
result_showing()
print(unprinted_designs)


normal_list = ['aaa','sss','ddd','fff','ggg','hhh']
sent_messages = []
def show_messages(normal_list_2):
    for message in normal_list:
        print(message)
    while normal_list:
        messages = normal_list.pop(0)
        sent_messages.append(messages)
    print(normal_list)
    print(sent_messages)
show_messages(normal_list[:])
print(normal_list)

'''传递任意数量形参'''
def toppings(*topping):
    print(topping)

toppings('sss','ddd')
