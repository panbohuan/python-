from Hello_World_24 import get_formatted_name

def test_first_last_name():
    formatted_name = get_formatted_name('leon','kell')
    assert formatted_name == 'Leon Kell'
