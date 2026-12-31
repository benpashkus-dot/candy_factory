print ("hello welcome to choclate factory")
amount=int(input("how many choclates will you need? "))
member=(input("are you a member yes/no "))
delivery=(input("do you want expres delivery? yes/no "))

if amount>10000:
    print ("contact customer suport")
elif amount<=0 :
    print ("error no amount enterd")
else:
    xlpack=amount//48
    reg1=amount-xlpack*48
    rpack=reg1//12
    reg2=reg1-rpack*12
    spack=reg2//4
    onepack=reg2-spack*4


    wh1=xlpack*800
    wh2=rpack*220
    wh3=spack*80
    wh4=onepack*18
    wheigt5=wh1+wh2+wh3+wh4
    wheigtkg=wheigt5/1000


    pr1=xlpack*120
    pr2=rpack*35
    pr3=spack*14
    pr4=onepack*4
    price=pr1+pr2+pr3+pr4
    orprice=price

    delivery2=0
    discount=False

    if xlpack>=3:
        price=price*0.90
    if member=="yes":
        if price>=200:
            price=price-15
            discount=True
    if delivery=="no" :       
        if price<300:
            delivery2=25
    if delivery=="yes":
        delivery2=50
        if wheigtkg>20:
            delivery2=delivery2+40
    if delivery=="yes":
        if onepack>0:
            print("warning in expres delivery single pralines can get lost")



    if wheigtkg<=5:
        print ("the delivery is whith ebike")
    if 20>=wheigtkg>5:
        print("the delivery is by car")
    if wheigtkg>20:
        print ("the delivery is whith a van")

    print (f"your delivery is {delivery2} nis")
    price=price+delivery2

    print (f"the order is {wheigtkg} kg and costs {price} nis")
    print (f"your original price was {orprice} nis ")

    if discount:
        print ("you got a 15 nis discount as a member and over 200 nis")
    if xlpack>=3:
        print("you got a 10percent discount for buying 3plus big boxes")
