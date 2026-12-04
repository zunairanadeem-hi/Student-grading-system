print("===============welcome to student grading system===========")
m1=int(input("enter the math marks:"))
m2=int(input("enter the science marks:"))
m3=int(input("enter the endlish marks:"))
student_dict={
    "math":m1,
    "science":m2,
    "english":m3
}
sum=student_dict["math"]+student_dict["science"]+student_dict["english"]
print("sum is:",sum)
avg=sum/3
print("avg is:",avg)
if(avg>=80):
    print("grade is A")
elif(avg>=50 and avg>=70):
    print("grade is B")
else:
    print("grade is F")
print("============thank to use=============")            
#find the word is palindrome 
str=input("enter the name:")
reversed_word=str[::-1]
if(str==reversed_word):
    print("word is palindrome")
else:
    print("word is not palindrome")
