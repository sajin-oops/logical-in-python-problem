n = int(input("Enter a number:"))
if n <=1:
    print("Weird")
elif n in range(2,5):
    print("Not Weird")
elif n in range(6,20):
    print("Weird")
else:
    print("Not Weird")

'''
Enter a number:2
Not Weird
'''