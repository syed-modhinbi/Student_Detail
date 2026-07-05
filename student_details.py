user=input("enter student name: ")
sub1=int(input("Enter subject 1:"))
sub2=int(input("Enter subject 2:"))
sub3=int(input("Enter subject 3:"))
total=sub1+sub2+sub3
avg=total/3.0
percentage=(total/300)*100
print("Name: ",user)
print("Total: ",total)
print("Average: ",avg)
print("Percentage: ",percentage)
if percentage>=35:
     print("Pass")
else:
    print("Fail")
