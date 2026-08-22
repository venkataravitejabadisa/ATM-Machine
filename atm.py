pin=int(input("Enter Your PIN:"))
if 4559==pin:
    print("1.Saving account\n2.Current accountn\n3.Exit")
    choose=int(input("select account:"))
    if choose==1 or choose==2:
        print("ATM MENU")
        print("1.Balance Enquiry\n2.Deposit\n3.Cash Withdrawal\n4.Pin Change\n5.Mini Statement\n6.Exit")
        choose=int(input("Select:"))
        intial=1500
        if choose==1:
            pin=int(input("Enter PIN:"))
            if 4559==pin:
                print("Balance:",intial)   
            else:
                print("Incorrect Pin")
                #break
        elif choose==2:
            amount=int(input("Diposit Amount:"))
            if amount%100!=0:
                print("Enter Amount in multiples of 500,200,100 only")
            else:
                a=amount//500
                rem=amount%500
                b=rem//200
                rem1=rem%200
                c=rem1//100
                print(f"500*{a}={500*a}")
                print(f"200*{b}={200*b}")
                print(f"100*{c}={100*c}")
                print(f"Total Amount={500*a+200*b+100*c}")
                print("1.correct Amount\n2.Incorrect Amount")
                choose=int(input("select:"))
                if choose==1:
                    print("Total Amount:",intial+amount)
                else:
                    print("Retry")
                #break
        elif choose==3:
            amount=int(input("Enter Withdrawal Amount:"))
            pin=int(input("Enter PIN:"))
            if 4559==pin:
                print("withdrawal completed")
                balance=intial-amount
                print("Remaining Balance:",balance)
            else:
                print("Incorrect Pin")
            #break
        elif choose==4:
            num=int(input("Enter Mobile Number:"))
            if num==num:
                otp=int(input("Enter OTP:"))
                if otp==otp:
                    a=input("Enter New PIN:")
                    b=input("Re-enter New PIN:")
                    if a==b:
                        print("PIN Successfully Changed")
                    else:
                        print("PIN Not Matched")
            #break
        elif choose==5:
            print("Mini Statement")  
            #break     
else:
    print("Incorrect PIN")

