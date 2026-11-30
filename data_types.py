#---------- STRINGS ----------

text = "Python Lab"

print(len(text))
print(text[0])
print(text[0:6])
print(text.lower())
print(text.upper())

text = " hello world " 

clean = text.strip() 
print(clean) 
print(clean.replace("world","AI")) 
words = clean.split(" ") 
print(words) 
print("-".join(words)) 
print(clean.find("world"))
print(clean.find("xyz"))

word = "Python"
#word[0]="J" -> TypeError
word = "J"+ word[1:]
print(word)

#---------- LISTS ----------

nums=[4,2,7,2] 
nums.append(9) 
print(nums)

nums.insert(1,5) 
print(nums)

nums.remove(2)
print(nums)

last=nums.pop()
print(last,nums) 

nums.sort()

print(nums) 
nums.reverse()
print(nums) 
print(nums.count(2))
print(nums.index(5))

fruits=["apple","banana","mango","kiwi"]
print(fruits[1:3])
fruits[0]="orange"
print(fruits)
mixed = [ "hello",3 ,2.5 , True]

#---------- TUPLES ----------

t = (10,20,30,20)
print(t[1])
print(t.count(20))
print(t.index(30))
# t[0] = 99
single = (5,)
not_tuple = (5)

print(type(single), type(not_tuple))
point = (3,5,8)
x,y,z = point 

print(x,y,z)

#---------- SETS ----------

A = {1,2,3}
B = {3,4,5}
print( A|B) #union
print(A&B) #intersection
print(A-B) #difference
A.add(6)
A.discard(10)
#A.remove(10)
print(A)
print({1,2,2,3,3,3})
empty=set()
print(type(empty))

print(type({}))  #{} on its own is an empty dictionary!


#---------- Dictionaries ----------

student={"name":"Sara","marks":85}
print(student["name"])
student["marks"]=90
student["grade"]="A"
print(student)
del student["grade"] #delete a key-value pair
print(student.keys())
print(student.values()) 
print(student.items()) #all (key,value)pairs

for key,value in student.items(): #loop over every pair
    print(key,"->",value) #print one pair per line

print(student.get("age","notfound"))

# Task 1: Strings
#---------- Task 1(a): length of a string----------
 
s = input("Enter a string: ")
print("Length:", len(s))  # len() counts every character

#---------- Task 1(b): convert it to uppercase + replace spaces with underscores----------

result = s.upper()
result = result.replace(" ", "_")
print("Result:", result)

# Task 2: Lists
#---------- Task 2(a): max and min----------

nums = []
for i in range(5):
    value = int(input(f"Enter integer {i + 1}: "))
    nums.append(value)

print("List:", nums)
print("Max:", max(nums))
print("Min:", min(nums))

#---------- Task 2(b): reverse with reverse() ----------

nums.reverse()
print("Reversed:", nums)

# Task 3: Tuples
#---------- Task 3(a): even numbers in a tuple ----------

numbers =  (12, 7, 20, 33, 8, 15, 42)
print("Tuple:", numbers)

print("Even numbers:", end=" ") # end=" " keeps the next print on this line

for n in numbers: # visit each number onebyone
    if n % 2 == 0: # remainder 0 when dividedby2means even
       print(n, end=" ") # print the even numberfollowedby a space

print() # move to a new line

# ---------- Task 3(b): tuple unpacking ----------

person = ("Ali", 20, "Lahore") # a tuple with exactly 3 values 
name, age, city = person # 1st value to name, 2nd to age, 3rd to city
print("Name:", name) # show the first unpackedvalue
print("Age:", age) 
print("City:", city)


# Task 4: Sets
#---------- Task 4(a): union and intersection ----------

A = {1, 2, 3, 4, 5} # create the first set
B = {4, 5, 6, 7, 8} 
union = A | B # all elements that are in A or B
intersection = A & B # only the elements that are in both
print("A:", A) 
print("B:", B) 
print("Union:", union) 
print("Intersection:", intersection)

# ---------- Task 4(b): remove duplicates from a list ----------

numbers = [1, 2, 2, 3, 4, 4, 5, 5, 5] # a list that contains repeated values
unique_set = set(numbers) # converting to a set removes duplicates
unique_list = list(unique_set) # convert back to a list 
print("Original:", numbers) # show the original list 
print("Without duplicates:", unique_list)

# Task 5: Dictionaries
# ---------- Task 5(a): create the dictionary ----------
# name is the key, marks is the value
students = {"Ali": 85, "Sara": 90, "Omar": 72}
print("Students:", students) 

# ---------- Task 5(b): add a new student ----------
students["Hina"] = 95 # new key, so Python adds a new entry
# show the dictionary with the new student
print("Updated:", students)

# ---------- Bonus: print one student per line ----------
for name, marks in students.items(): # loop over each(key,value) pair
    print(name, ":", marks)

new_name = input("New student name: ") # read the name as text 
new_marks = int(input("Marks: ")) # read the marks and convert to int
students[new_name] = new_marks # add the entry using the typed values
print("Updated:", students)

#Practice'

#---------- TASK 1: SENTENCE WORD COUNT AND REVERSE ----------

sentence = input("Enter a sentence: ")

words = sentence.split()

print("Number of words:", len(words))
print("Words in reverse order:", words[::-1])

#---------- TASK 2: SORT NUMBERS ----------

numbers = []

for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

numbers.sort()

print("Sorted list:", numbers)
print("Second largest number:", numbers[-2])

#---------- TASK 3: NAMES STARTING WITH A ----------

names = ("Ali", "Sara", "Ahmed", "Esha", "Ayesha", "Hamza")

print("Names starting with A:")

for name in names:
    if name.startswith("A"):
        print(name)

#---------- TASK 4: SET OPERATIONS ----------

AI = {"Ali", "Sara", "Ahmed", "Esha"}
Databases = {"Sara", "Ahmed", "Hamza", "Ayesha"}

print("Students in both courses:", AI & Databases)
print("Students in AI only:", AI - Databases)

#---------- TASK 5: STUDENT MARKS ----------

student_marks = {
    "Ali": 85,
    "Sara": 92,
    "Ahmed": 78,
    "Esha": 95,
    "Hamza": 88
}

highest_student = max(student_marks, key=student_marks.get)

average = sum(student_marks.values()) / len(student_marks)

print("Highest scoring student:", highest_student)
print("Highest marks:", student_marks[highest_student])
print("Class average:", average)
