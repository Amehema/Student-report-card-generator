from main import *

try:
    print("\nStudent Report Card Generator")
    ch=int(input("\n1.Login. \n2.Register.\nEnter an option:"))
    if ch==1:
        u=input('\nEnter user name:')
        p=input('Enter password:')
        res=check(u,p)
        if res:
            menu()
        else:
            print('\nuser name / password is wrong...')
    elif ch==2:
        u=input('\nEnter user name:')
        p=input('Enter password:')
        reg(u,p)
    else:
        print("\nwrong value....")
except Exception as e:
	print(f'Error {e}')