# now we ARE GOING TO Write a program to to print student result card 
math= int(input("Enter number of math : "))
if(math>100):
    print(" Incorrect :Total number of math is 100")
    exit()
english = int(input("Enter number of English  : "))
if(english>100):
    print(" Incorrect :Total number of English is 100")
    exit()
physic = int(input("Enter number of physic : "))
if(physic>100):
    print(" Incorrect :Total number of physic is 100")
    exit()

biology = int(input("Enter number of biology : "))
if(biology>100):
    print(" Incorrect :Total number of Biology is 100")
    exit()

obtainedMarks = sum([math,english,physic,biology])

totalmarks= 400
print("obtained marks = ",obtainedMarks,"\n Total Marks =",totalmarks)


percentage = obtainedMarks/totalmarks* 100
if(percentage>=80 and percentage<=100) :
    print("grade : A")
elif(percentage>=70 and percentage<80) :
    print("grade : B")

elif(percentage>=60 and percentage<70) :
    print("grade : C")

elif(percentage>=50 and percentage<60) :
    print("grade : D")
else: print("Fail , Try next time ")