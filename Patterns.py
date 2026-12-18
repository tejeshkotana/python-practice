n = int(input("Enter any  number:" ))    #right anglr triangle
print(n)
for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    print()

n = 5        #triangle pattern

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

n = 5        #Pyramid Pattern

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

n = 5       #Pyramid Pattern

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")

    for k in range(2 * i - 1):
        print("*", end=" ")

    print()


n = 5       #Diamond Pattern

# Upper half
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")

    for k in range(2 * i - 1):
        print("*", end=" ")
    print()

for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end="")

    for k in range(2 * i - 1):
        print("*", end=" ")
    print()

n = 5       #Hollow Square Pattern

for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

n = 5         #Hollow Pyramid Pattern

for i in range(1, n + 1):

    for j in range(n - i):
        print(" ", end="")

    for k in range(1, 2 * i):

        if k == 1 or k == 2 * i - 1 or i == n:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()

n = 5    #Number Triangle Pattern

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


n = 5   #Pascal Triangle Pattern7
for i in range(n):
    num = 1

    for j in range(n - i - 1):
        print(" ", end=" ")

    for j in range(i + 1):
        print(num, end="   ")
        num = num * (i - j) // (j + 1)

    print()