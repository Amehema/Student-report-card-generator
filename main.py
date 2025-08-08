import dbcon

def check(u,p):
    db=dbcon.crud()
    res=db.login(u,p)
    return res
def reg(u,p):
    db=dbcon.crud()
    db.register(u,p)
    
def menu():
    c=dbcon.crud()
    print("\nwelcome..")
    while True:
        try:
            print("\n----Menu----\n1.Add records. \n2.Update student record. \n3.view records \n4.delete a record. \n5.share records \n0.Exit")
            ch=int(input('Enter your choice: '))
            if ch == 1:
                sid=int(input("\nEnter student id:"))
                name=input("Enter Student name: ")
                m1=int(input("Enter mark1: "))
                m2=int(input("Enter mark2: "))
                m3=int(input("Enter mark3: "))
                tot=m1+m2+m3
                avg=tot/3
                if(avg>=75):
                    gd="A"
                elif(avg>=45 and avg<75):
                    gd="B"
                else:
                    gd="C"
                c.added(sid,name,m1,m2,m3,tot,avg,gd)
            elif ch == 2:
                sid=int(input('\nStudent id: '))
                name=input('Student name: ')
                c.update(sid,name)
            elif ch == 3:
                choice=int(input("\n1.View specific student report. \n2.list all the report.\nEnter an option :"))
                if(choice==1):
                    sid=int(input("\nStudent id: "))
                    c.detail(sid)
                elif(choice==2):
                    c.detail()
            elif ch == 4:
                sid=int(input("\nStudent id: "))
                c.delete(sid)
            elif ch==5:
                choice=int(input("\n1.Import student detail into CSV. \n2.Export student detail into a database.\nEnter an option :"))
                if(choice==1):
                    c.fetchdb()
                elif(choice==2):
                    c.fetchcsv()
            elif ch == 0:
                print('\nThe End...')
                break
            else:
                print('\nworng value...')
        except ValueError:
            print("The input has to be either integer / string")
        except ZeroDivisionError:
            print("\nEnter minimum mark as 1...")