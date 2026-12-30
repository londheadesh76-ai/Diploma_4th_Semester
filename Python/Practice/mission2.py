# Smart Password Analyzer
def Cal_Strength():
    flag=0
    for _ in List:
        if(_!=0):
            flag+=1
    if(flag==4 and len(Pass)>=8):
        return "Strong"
    elif(flag==4 and len(Pass)<8):
        return "Medium"
    else:
        return "Weak"

Pass=input("Enter Password: ")
upper=lower=digit=specialChar="No"
ucount=lcount=dcount=scount=0
for _ in Pass:
    if(_.isupper()):
        upper="Yes"
        ucount+=1
    if(_.islower()):
        lower="Yes"
        lcount+=1
    if(_.isdigit()):
        digit="Yes"
        dcount+=1
    if(not(_.isalnum()) and not(_.isspace())):
        specialChar="Yes"
        scount+=1
List=[ucount,lcount,dcount,scount]

print(f"Password Length: {len(Pass)}")
print(f"Uppercase: {upper}, {ucount}")
print(f"Lowercase: {lower}, {lcount}")
print(f"Digit: {digit}, {dcount}")
print(f"Special Character: {specialChar}, {scount}")
print(f"Password Strength:{Cal_Strength()}")


