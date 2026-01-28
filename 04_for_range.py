
 # START

# x = 1
# while x <= 10:
#     print(x, end=" ")
#     x += 1
#
# x = 1
# while True:
#     print(x, end=" ")
#     x += 1
#     if x > 10:
#         break

# also defined the x
for x in range(1, 10 + 1):
    print(x, end= ' ')
print()

 # input 10 numbers
# we use _ usually when we not use it during the loop
for _ in range(2, 11 + 1):
    number = int(input('number?'))

 # input 10 grades
 # if grade < 0 or grade > 100 then dont count this grade
 # if grade = -999 then exit the loop
 # print avg, if exist
_sum = 0
_counter = 0
for _ in range(1, 10 + 1):
    grade = int(input('grade?'))

    if grade == -999:
        break
    if grade < 0 or grade > 100:
        continue

    _counter += 1
    _sum += grade

# x == 1
for x in range(1, 3 + 1):
    print(x)

# while-true (= do_while) = inf
# break
# continue
# for in range


# STOP