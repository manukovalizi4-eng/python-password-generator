import random
import string
lower_letters=string.ascii_lowercase
upper_letters=string.ascii_uppercase
numbers=string.digits
symbol=string.punctuation
all_char=lower_letters+upper_letters+numbers+symbol
def generate_password(lenght):
    if lenght<12:
        lenght=12
    password=[
        random.choice(lower_letters),
        random.choice(upper_letters),
        random.choice(numbers),
        random.choice(symbol)
    ]
    while len(password)<=lenght:
        password.append(random.choice(all_char))
    random.shuffle(password)
    return "".join(password)
my_password=generate_password(10)
print(my_password)