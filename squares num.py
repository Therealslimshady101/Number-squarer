while True:
    number = int(input("Enter a number between 1 and 100: "))
    
    if 1 <= number <= 100:
        break  
    else:
        print("Invalid input, please try again.")

for x in range(1, number + 1):
    print(x * x)
