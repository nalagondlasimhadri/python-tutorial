 #x = input("enter the string")
#for s in x:
 # print(s+s, end="")
#--------------------------------------------
"""
x =input("Enter your favorite channel name: ")
print(len(x))
if "si"  in x:
  print("si undhii mwa")
print(x.upper())
print(x.lower())
print(x.strip())
print(x.replace("si" , "su"))
print(x.split(" "))
print(x[2:5])
print(x[2:])
print(x[:5])
print(x)
"""

#s = "12345677654321"
#print(s == s [::-1])

"""
def is_palindrome(s):
  s = s.lower()
  return s ==s[::-1]

print(is_palindrome(input("enter the name: ")))
"""
#-----------------------------------------------------
#x = input(('enter the name : '))
#print(len(x))
"""
def char_frequency(s):
  freq = {}
  for char in s:
    if char in freq:
      freq[char] += 1
    else:
      freq[char] = 1
  return freq
string = "simhadri"
print(char_frequency(string))


from collections import Counter
x = "google.com"
freq = Counter(x)
print(freq)

"""
#x = input("enter the string")
#reversed = x[::-1]
#print(reversed)

#def remove_nth_index(s, n):
 #   return s[:n] + s[n+1:]

#x = input("enter the string")
#index_remove = 6
#result = remove_nth_index(x, index_remove)
#print(result)
"""
def first_middle_last(s):
    length = len(s)
    if length == 0:
        return "" #returns the empty string if input is empty
    middle_index = length // 2
    return s[0] + s[middle_index] + s[-1]

x = input("enter your name")
result = first_middle_last(x)
print(result)
   """
 
 #RECURSION PROBLEMS

# def factorial(n):
#   if n == 0:
#     return 1
#   else:
#     return n * factorial(n-1)
  
# print(factorial(int(input("Enter the number:"))))

# list = ["apple","mango","orange","banana","grapes"]
# print(list[-1])
# print(list[2:-1])
# print(list[:2])
# print(list[2:])

# thislist = ["apple","mango","orange","banana","grapes"]
# thislist[0] = "blackcurrant"
# if "blackcurrant" in thislist:
#   print("yes, 'blackcurrant' is in this list")
# else:print("no there")

# thislist = ["apple","mango","orange","banana","grapes"]
# models = ["car", "bike", "cycle"]
# # thislist.append("kiwi")
# # thislist.insert(1,"pineapple")
# # thislist.extend(models)
# # thislist.remove("mango")
# #thislist.pop(0)
# #thislist.pop()
# # thislist.clear()
# # models.clear()
# thislist.reverse()
# print(thislist,models)

# thislist = ["apple","mango","orange","banana","grapes"]

# for x in thislist:
#   if x == "banana":
#     print("yes banana is there")

# number = [1,2,3,45,17,19,20,4,6]
# ans = 0
# for x in number:
#   if x > ans:
#     ans = x
# print(ans)

thislist = ["apple","mango","orange","banana","grapes"]
thislist.sort()
print(thislist)


   
 

 