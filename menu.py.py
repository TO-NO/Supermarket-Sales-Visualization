print('''menu
       1.value meal   155
       2. share box    200
       3. happy meal   75''')
x=input("choose your meal\n")
if x=="1" or x=="2" or x=="3":
    q=int(input("enter quntity \n"))
    if x=="1":
        c="value meal"
        price=155
    elif x=="2":
        c="share box"
        price=200 
    elif x=="3":
        c="happy meal"
        price=100
    final=price*q
    print(f"your choice : {c}\n quntity : {q}\n total price {final} ")
else:
    print("choose 1.2.3")