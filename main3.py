def onSquareTime(n):
    iterations=0
    for i in range(0,n):
        for j in range (0,n):
            print("$", end=" ")
            iterations+=1
        print("")
    print(f"when n is {n}, iterations is {iterations}")

n=int(input("enter a number: "))
onSquareTime(n)