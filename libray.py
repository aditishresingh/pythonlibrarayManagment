print("WELCOME TO LIBRARY")
NAME= input("Whats your name?")
dicty={}
scifi={"The left hand of darkness":500,"Nighteen Eighteen four":200,"All system Reds":400,"Hyperion":400,"Kindered":700}
mystery={"Murder on the Orient Express":400,"The Vinci code":300,"The Women in white":800,"The name of the rose":500,"Where the Crawdads Sings":1000}
bio={"The Diary of the young girl":900,"Born a Crime":500,"Savage Beauty":250,"Catherine the great":700,"Churchill":300,"Angela's Ashes":800}
drama={"As you like it":650,"Me before you":350,"My Sister keeper":200,"The taming of the shrew":300,"The lovely bones":270,"Litte women":700}
ans=input("Enter Y TO start")
while ans=="Y":
    print("here is our library menucard")
    print("if you want to choose a book froom scifi press A")
    print("if you want to choose a book froom mystery press B")
    print("if you want to choose a book froom biography press c")
    print("if you want to choose a book froom Drama press D")
    genre= input("Enter gerne you want to enter")
    if genre=="A":
      dicty= scifi.copy()
      print("you can choose from",scifi)
      print("Enter the code of the book you want to read")
      n=(input("ENTER THE BOOK NAME YOU WANT TO READ"))
      ans=input("Enter Y if you want to change your order. If there is no need for that than enter J")
    elif genre=="B":
      dicty=mystery.copy()
      print("you can choose from",mystery)
      n=(input("ENTER THE BOOK NAME YOU WANT TO READ"))
      ans=input("Enter Y if you want to change your order. If there is no need for that than enter J")
    elif genre=="C":
      dicty=bio.copy()
      print("you can choose from",bio)
      n=(input("ENTER THE BOOK NAME YOU WANT TO READ"))
      ans=input("Enter Y if you want to change your order. If there is no need for that than enter J")
    elif genre=="D":
       dicty=drama.copy()
       print("you can choose from",drama)
       n=(input("ENTER THE BOOK NAME YOU WANT TO READ"))
       ans=input("Enter Y if you want to change your order. If there is no need for that than enter J")
print("your bill is here",)
print("Book you ordrerd:",n)
print("The price of the book is:",dicty[n])
pay=int(input("ENTER THE AMOUNT"))
if pay>dicty[n]:
  print("Here is your change", pay-dicty[n],"thanks for coming")
elif pay==dicty[n]:
  print("Thanks for coming")
if pay<dicty[n]:
  print("Dear",NAME,"you havent paid",dicty[n]-pay,"yet")
  payleft=int(input("Enter the amount left"))
  if payleft==(dicty[n]-pay):
    print("thank for coming")
  else:
    print("Sir please pay proper amount or your order is cancelled.")

