#print function and loops
def multiplication_table(n):
    for i in range(1, 20):
        print(f"{n} x {i} = (n*i)")
    
    num = int(input("Enter your numer: "))
    multiplication_table(num)
    
