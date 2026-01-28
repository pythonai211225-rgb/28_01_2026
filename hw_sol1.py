
# START

grade = int(input('grade?'))

#if not 0 <= grade <= 100:
if grade > 100 or grade < 0:
    print('invalid')
elif grade >= 80:
    print('VERY GOOD')
elif grade >= 60:
    print('NOT BAD')
elif grade >= 40:
    print('TRY HARDER')
else:
    print('NEED MORE EXERCISE')

# STOP