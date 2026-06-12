# Take input
print("Floyd's Triangle")
n = int(input("Enter the number of rows: "))
p = 1
#outer loop to handle number of rows
for i in range(n):
    #inner loop to handle the number of columns
    for j in range(i+1):
        #display result
        print(p, end=" ")
        p = p + 1
    print()     