def is_disarium(n):
    return n == sum(int(d)**(i+1) for i, d in enumerate(str(n)))

num = input("Enter a number: ")

if num.isdigit():
    num = int(num)
    print("Disarium" if is_disarium(num) else "Not Disarium")
else:
    print("Please enter a valid number")