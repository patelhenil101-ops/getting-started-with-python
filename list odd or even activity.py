def square_numbers(start, end):
    odd=[]
    even=[]
    for i in range(start, end+1):
        square=i**2

        if square % 2==0:
            even.append(square)
        else:
            odd.append(square)
            print("Odd square:", odd)
            print("Even squares:", even)

start = int(input("Enter you starting number:"))
end = int(input("Enter your end number"))

square_numbers(start, end)