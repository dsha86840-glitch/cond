ch=input("enter a character")
if ch.isupper():
    print(f"{ch} this is uppercase")
elif ch.islower():
    print(f"{ch} this is lowercase")
elif ch.isdigit():
    print(f"{ch} this is digit")    
else:
    print(f"{ch} special symbol")    
