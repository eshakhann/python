# STRINGS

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
