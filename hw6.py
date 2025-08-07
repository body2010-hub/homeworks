rows = int(input("How many rows in triangle do you want? "))


for i in range(1, rows + 1):
    spaces = rows - i 

    stars = 2 * i - 1

    line = ' ' * spaces + '*' * stars


    print(line)

