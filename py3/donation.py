print("Hello world from py3")

#
name = input ("enter your name")
donation = int(input("enter the amount of your donation"))

if donation <=100 and donation > 50:
    print (name + ", Thank for your donation please accept a complementary gift!")
elif donation <50 and donation >0:
    print (name + ",Thanks for your donation!") 
else:
    print (f"{name},Thanks for your support!")