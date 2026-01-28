
# START

number = int(input('number?'))

if number <= 1:
    print('not prime')
else:
    i = 2
    while number % i != 0:
        i += 1
    if i == number:
        print('prime')
    else:
        print('not prime')

# STOP


# STOP