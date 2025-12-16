import random
'''side=random.randint(0,2)
if side==1:
    print("Head")
else:
    print("tails")'''
names=input("enter random names:")
names_list=names.split(",")
print(f"{random.choice(names_list)} will pay the bill")