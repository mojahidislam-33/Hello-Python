"""
String Operations (স্ট্রিং নিয়ে কাজ)
String হলো character-এর একটা sequence। Python-এ string নিয়ে অনেক ধরনের operation করা যায় 
— যোগ করা, কাটা, খুঁজা, পরিবর্তন করা ইত্যাদি।

"""

"""
1.String Concatenation (জোড়া লাগানো)
+ অপারেটর দিয়ে দুইটা string জোড়া লাগানো যায়।
"""
first_name = "Mojahid"
last_name = "Islam"
full_name = first_name + " " + last_name
print(full_name)



"""
2.String Repetition (বারবার পুনরাবৃত্তি)
* অপারেটর দিয়ে string কে বারবার repeat করা যায়।
"""
laugh = "ha" * 3
print(laugh)        #hahaha

line = "-" * 20
print(line)         #--------------------


"""
3.String Indexing (নির্দিষ্ট character বের করা)
প্রতিটা character-এর একটা position বা "index" থাকে, যেটা 0 থেকে শুরু হয়। 
Negative index দিয়ে পেছন থেকেও গোনা যায় (-1 থেকে শুরু)।
"""
word = "Python"

print(word[0])     # P - প্রথম character
print(word[1])     # y - দ্বিতীয় character
print(word[-1])    # n - শেষ character
print(word[-2])    # o - শেষ থেকে দ্বিতীয়


"""
4.String Slicing (অংশবিশেষ কেটে নেওয়া)
string[start:end] দিয়ে একটা অংশ কেটে নেওয়া যায়।
start থেকে শুরু হয়ে end-এর আগ পর্যন্ত (end exclude হয়)।
"""
word = "Programming"

print(word[0:6])     # Progra - 0 theke 5 porjonto
print(word[3:])      # gramming - 3 theke sheshh porjonto
print(word[:4])      # Prog - shuru theke 3 porjonto
print(word[:])       # Programming - purota
print(word[-5:])     # mming - shesh 5 ta character


# 5️⃣ String Length — len()
name = "Bangladesh"
print(len(name))       # output:10



# 6️⃣ Common String Methods
"""
.upper()	    সব বড় হাতের অক্ষরে রূপান্তর
.lower()	    সব ছোট হাতের অক্ষরে রূপান্তর
.strip()	    শুরু ও শেষের space বাদ দেয়
.replace()	    নির্দিষ্ট অংশ পরিবর্তন করে
.split()	    নির্দিষ্ট চিহ্ন দিয়ে ভেঙে list বানায়
.find()	        নির্দিষ্ট অংশের index খুঁজে বের করে
.count()	    কতবার আছে সেটা গোনে
.startswith()	নির্দিষ্ট অংশ দিয়ে শুরু কিনা চেক করে
.endswith()   	নির্দিষ্ট অংশ দিয়ে শেষ কিনা চেক করে

"""
text = "  I Love Python Programming  "

print(text.upper())         
print(text.lower())
print(text.strip())
print(text.replace("Python", "Java"))    # I Love Java Programming
print(text.strip().split(" "))           # ['I', 'Love', 'Python', 'Programming']
print(text.find("Python"))
print(text.count("o"))
print(text.strip().startswith("I"))
print(text.strip().endswith("ing"))



#7️⃣ String Formatting (বিভিন্ন ভ্যারিয়েবল একসাথে দেখানো)

# method-1: + দিয়ে concatenation (কষ্টকর)
name = "Mojahid"
age = 24
print("my name is " + name + " and i am " + str(age) + " years old")

# Method-2: f-string (সবচেয়ে জনপ্রিয় ও সহজ পদ্ধতি)
# variable-কে সরাসরি {} এর মধ্যে বসিয়ে দেওয়া যায়, str() করার দরকার নাই।
print(f"my name is {name} and i am {age} years old" )

# f-string-এর মধ্যে সরাসরি calculation-ও করা যায়:
price=100
quantity=5
print(f"total price: {price*quantity}tk  ")


# 8.Membership Check (in / not in)
# কোনো character বা অংশ string-এর মধ্যে আছে কিনা চেক করা যায়।

sentence = "I love Python programming"

print("Python" in sentence)        # True
print("Java" in sentence)          # False
print("Java" not in sentence)      # True