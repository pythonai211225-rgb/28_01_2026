
# START

# input grades until got -999
# calc avg and number of grades
# grade > 100 or grade < 0 will be ignored

_sum = 0
i = 0

while True:

    grade = int(input('grade?'))

    if grade == -999:
        break

    if grade > 100 or grade < 0:
        continue  # go to while -- makpetza

    i += 1
    _sum += grade
    # makpetza

if i == 0:
    print('no grades')
else:
    _avg = _sum / i
    print("avg", _avg)
    print("i", i)


# input numbers until you got a POSITIVE number divided by 7 without reminder
# ignore negative numbers
# count how many positive numbers you got, and how many  negative numbers you got
# sum all the positive numbers
# after loop finished print the highest positive number

# STOP