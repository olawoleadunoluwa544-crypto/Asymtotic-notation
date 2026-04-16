def onTime(n):
    iterations=0
    for i in range(1,n+1):
        iterations+=1
    print(f"when 'n' is {n}, iterations is {iterations}")
n=int(input("enter a number: "))
onTime(n)