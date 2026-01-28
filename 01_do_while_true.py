
# START

a = b = c = None

# run until a > b and c = a * b * 2 - a

while True:
    a = int(input('a?'))
    b = int(input('b?'))
    c = int(input('c?'))

    if a > b and c == a * b * 2 - a:
        break
# STOP