# Consider conditional expressions for simple inline logic

i = 3
x = "even" if i % 2 == 0 else "odd"
print(x)

def fail():
    raise Exception("Oops")

x = fail() if False else 20
print(x)

result = [x / 4 for x in range(10) if x % 2 == 0]
print(result)

for a in range(10):
    print(a)

