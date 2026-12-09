from modules import Order2
from  modules import Order3
from modules import Order4

print("===================================")
print("Square Matrix Calculator")
print("===================================")
a = int(input("Choose Order (2 - 4): "))
if a==2:
    print("===================================")
    print("Order 2 Matrix...")
    Order2.main()
elif a==3:
    print("===================================")
    print("Order 3 Matrix...")
    Order3.main()
elif a==4:
    print("===================================")
    print("Order 4 Matrix...")
    Order4.main()
else:
    print("===================================")
    print("Invalid Order! Choose between 2 and 4")
    print("===================================")
