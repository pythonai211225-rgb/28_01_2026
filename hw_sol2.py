
# START

cols = int(input('cols?'))
rows = int(input('rows?'))

print('rows=', rows, ' cols=', cols)
row = 0
while row < rows:
    col = 0
    while col < cols:
        print('*', end="")
        col += 1
    print()
    row += 1

# STOP