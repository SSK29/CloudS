
import re
p=input("Enter password: ")
score=0
if len(p)>=8: score+=1
if re.search(r"[A-Z]",p): score+=1
if re.search(r"[0-9]",p): score+=1
if re.search(r"[!@#$]",p): score+=1
print("Security score:",score,"/4")
