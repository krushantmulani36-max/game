import random

computer=random.choice(["stone","paper","scissor"])

you=str(input("\nEnter stone , paper or scissor : "))

if(computer==you):
    print(f"\nComputer Choosed : {computer} \nYou choosed : {you}")
    print("\nSo , It's a draw...!")
    
elif(computer=="stone" and you=="paper"):
    print(f"\nComputer Choosed : {computer} \nYou choosed : {you}")
    print("\nSo , You Won...")
    
elif(computer=="stone" and you=="scissor"):
    print(f"\nComputer Choosed : {computer} \nYou choosed : {you}")
    print("\nSo , You lost...")
    
elif(computer=="paper" and you=="scissor"):
    print(f"\nComputer Choosed : {computer} \nYou choosed : {you}")
    print("\nSo , You Won...")
    
elif(computer=="paper" and you=="stone"):
    print(f"\nComputer Choosed : {computer} \nYou choosed : {you}")
    print("\nSo , You lost...")
    
elif(computer=="scissor" and you=="stone"):
    print(f"\nComputer Choosed : {computer} \nYou choosed : {you}")
    print("\nSo , You Won...")
    
elif(computer=="scissor" and you=="paper"):
    print(f"\nComputer Choosed : {computer} \nYou choosed : {you}")
    print("\nSo , You lost...")
    
else:
    print("\n\n\tInvalid Choice...")

