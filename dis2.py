print ("hello")
member=(input("are you a member? yes/no " ))
amount=int(input("how much is your total? " ))
day=(input("what day is it? " ))
if day=="friday" :
    hour=(input("is it before 12:00? yes/no "))
else: hour="no" 
age=(input("are you over 67? yes/no "))
if age=="yes" :
    service=int(input("for how many years did you serve? "))
else: service=-2
if amount>=500:
    amount1=amount/100*80
if 500>amount>=200 :
    amount1=amount/100*90
if 100<amount<200 :
    amount1=amount/100*95
if amount<100:
    amount1=amount
if member=="yes":
    amount1=amount1/100*95
if age=="no":
    service=-1
if service==0:
    amount1=amount1/100*92
if 0<service<3:
    amount1=amount1/100*90
if service>=3:
    amount1=amount1/100*85
if hour=="yes":
    amount1=amount1/100*97
amount2=amount1
if day=="thuesday":
    if amount>=300:
        amount2=amount-50
else:
   int: amount2=amount1
amount3=amount2-amount1
if amount3>0:
    print(f"your total is {amount1} nis" )
if amount3<=0:
    print(f"your total is {amount2} nis" )





