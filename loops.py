"""
i = 1
while i < 7 :
  if i %2 == 0:
     break
    i += 1
  print(i)
  i += 1
print(f"while loop has stopped at value as {i}" )
"""
#------------------------------------------------------
"""
i = int(input("enter the number"))
ans = 0

while i > 1:
  ans += 1
  if i %2 == 0:
    i /= 2
  else :
    i -= 1
print(f"result = {ans}")
"""
#----------------------------------------------------------
"""
#mulitiplication table

x = int(input("enter the number"))

for i in range(1,12):
  #print(f"{i*x}")
  print(f"{x} * {i} = {i*x}")

"""
#-----------------------------------------------------------
#numbers = [10,20,30,40,50]

#for num in reversed(numbers):
#  print(num)

#-----------------------------------------------------
"""
total = 0

for i in range(5):
  num = float(input(f"enter number {i+1}: "))
  total += num
average = total / 10
print("average is",average)

"""
#---------------------------------------------------------------
"""
numbers = [12,20,35,45,155,65,55,200,300,8,125,410,510,5,100,125]

for num in numbers:
  if num > 500:
    break
  if num > 400:
    continue
  if num % 5 == 0:
    print(num)
 """
#---------------------------------------------------------------
#PATTERN AND TABLE PROBLEMS
"""
for i in range(1,6):
  for j in range(1, i+1):
    print(j, end='')
  print()

x = int(input("enter the number:"))

for i in range(1,11):
  print(f"{x} * {i} = {i*x}")

   """
  #--------------------------------------------------------
#CONDITIONAL ITERATION

""" 
for num in range(100, 501):
    if num % 11 == 0 and num % 2 != 0:
        print(num)
  
for num in range(1,21):
  if num % 2 == 0 or num % 3 == 0:
    continue
  print(num) 

  """
#------------------------------------------------------------
#Keep accepting numbers from the user until they enter zero. Display the sum and average of all numbers entered
"""
total 0
count = 0

while True:
  num = float(input("enter a number (0 to stop): "))
  if num == 0:
    break
  total += num
  count += 1

if count > 0:
  average = total/count
  print("Sum of numbers:", total)
  print("Average of numbers",average)
else:
  print("No numbers were entered.")
  """
#---------------------------------------------------------
#REVERSED NEESTED LOOP
#Find all prime numbers between two numbers (accepted from the user) using a loop.

#rows = 5

#for i in range(rows, 0, -1):
  #for j in range(i,0,-1):
   # print(j, end='')
  #print()

#-----------------------------------------------------------------
#IT PRINTS THE PRIME NUMBERS
 
start = int(input("Enter satart value: "))
end = int(input("Enter end value: "))

for num in range(start, end+1):
  if num > 1:
    for factor in range(2,num):
      if num % factor == 0:
        break

    else:
      print(num) 

      
#-----------------------------------------------------------------
