# Consider conditional expressions for simple inline logic

i = 3
x = "even" if i % 2 == 0 else "odd"
print(x)

def fail():
    raise Exception("Oops")

x = fail() if False else 20
print(x)

