from pymysql import*
import csv
from multipledispatch import *
from abc import ABC,abstractmethod
import os

class dml(ABC):
    @abstractmethod
    def added(self,sid,name,m1,m2,m3,total,avg,gd):
        pass
    @abstractmethod
    def update(self,sid,name):
        pass
    @abstractmethod
    def delete(self,sid):
        pass        
        
class crud(dml):
    def __init__(self):
        self.__con=connect(host='localhost',user='root',password='python',db='demo') 
    
    def login(self,u,p):
        q="select *from login where user='{0}' and password='{1}'".format(u,p)
        cur=self.__con.cursor()
        cur.execute(q)
        res=cur.fetchall()
        k=0
        for i in res:
            for j in i:
                k=k+1
        if k==0:
            return False
        else:
            return True
            
    def register(self,u,p):
        q=f"insert into login(user,password) values('{u}','{p}')"
        cur=self.__con.cursor()
        res=cur.execute(q)
        print('\nSuccessfully Registered ...' if res!=0 else "\nFailed...")
        self.__con.commit()
        cur.close()
            
    def added(self,sid,name,m1,m2,m3,total,avg,gd):
        q=f"insert into student(sid,sname,mark1,mark2,mark3,total,average,grade) values({sid},'{name}',{m1},{m2},{m3},{total},{avg},'{gd}')"        
        cur=self.__con.cursor()
        res=cur.execute(q)
        self.__con.commit()
        print('\nSuccessfully Records Added...' if res!=0 else "\nFailed...")
        cur.close()
        print()
    def update(self,sid,name):
        q="update student set sname='{0}' where sid={1}".format(name,sid)
        cur=self.__con.cursor()
        res=cur.execute(q)
        self.__con.commit()
        print('\nSuccessfully Record Updated...' if res!=0 else "\nFailed...")
        cur.close()
        print()
    @dispatch(int)
    def detail(self,sid):
        print("\n--Student Records--")
        q=f"select *from student where sid={sid}"
        cur=self.__con.cursor()
        cur.execute(q)
        res=cur.fetchall()
        for i in res:
            for j in i:
                print(j,end="|")
            print()
        cur.close()
        print()
    @dispatch()
    def detail(self):
        print("\n--All Records--")
        q="select *from student"
        cur=self.__con.cursor()
        cur.execute(q)
        res=cur.fetchall()
        for i in res:
            for j in i:
                print(j,end="|")
            print()
        cur.close()
        print()
    def delete(self,sid):
        q="delete from student where sid='{0}'".format(sid)
        cur=self.__con.cursor()
        res=cur.execute(q)
        self.__con.commit()
        cur.close()
        print("\nRecord Delete..." if res!=0 else '\nfailed')
        print()
        
    def fetchdb(self):
        #selecting all the element
        q="select *from student"
        cur=self.__con.cursor()
        cur.execute(q)
        res=cur.fetchall()
        #select csv file to save
        name=input("\nEnter file name:")#studentdetail.csv
        fil=open(name,'a',newline='')
        m=csv.writer(fil)
        for i in res:
            m.writerow(i)
        fil.close()
        print('\nSuccessfully save in ',name,"...")
        
    def fetchcsv(self):
        #fetching the data from csv
        name=input("\nEnter file name:")#C:/Users/ELCOT/Desktop/Python programing file/python 18/project/stu.csv
        if os.path.exists(name):
            fil=open(name,'r')
            r=csv.reader(fil)
            #insert
            cur=self.__con.cursor()
            for i in r:
                q="select *from student where sid={0}".format(i[0])
                cur.execute(q)
                res=cur.fetchall()
                n=0
                for j in res:
                    for k in j:
                        n=n+1
                if n==0:
                    tot=int(i[2])+int(i[3])+int(i[4])
                    avg=tot/3
                    if(avg>=75):
                        gd="A"
                    elif(avg>=45 and avg<75):
                        gd="B"
                    else:
                        gd="C"
                    ins=f"insert into student(sid,sname,mark1,mark2,mark3,total,average,grade) values({i[0]},'{i[1]}',{i[2]},{i[3]},{i[4]},{tot},{avg},'{gd}')"
                    cur.execute(ins)
            self.__con.commit()
            cur.close()
            print("\nStudent Records stored in database..")
        else:
            print("\nFile not defined..")
        