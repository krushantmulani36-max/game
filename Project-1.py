'''
1 for Snake
-1 for Water
0 for gun
'''

import random

comdict=random.choice([-1,0,1])
compdic={1:"snake",-1:"water",0:"gun"}
computer=compdic[comdict]
you=(input("Enter Choice : "))
youdict={"snake":1,"water":-1,"gun":0}
younum=youdict[you]

if(computer==younum):
    print("\nDraw ! ")
    
elif(computer==-1 and younum==1):
   print("\nYou Win!")
elif(computer==-1 and younum==0):
        print("\nYou Lose!")
elif(computer==1 and younum==-1):
        print("\nYou Lose!")
elif(computer==1 and younum==0):
     print("\nYou Win!")
elif(computer==0 and younum==1):
        print("\nYou Lose!")
elif(computer==0 and younum==-1):
    print("\nYou Win!")
else:
      print("Something Went Wrong \n Invalid Choice....")