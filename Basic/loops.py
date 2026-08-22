"""
Loops (লুপ)
Loop ব্যবহার করা হয় যখন কোনো কাজ বারবার repeat করতে হয়। যেমন ১ থেকে ১০০ পর্যন্ত সংখ্যা প্রিন্ট করা 
— এটা ১০০ বার print() না লিখে loop দিয়ে সহজেই করা যায়।

Python-এ দুই ধরনের loop আছে:
1.for loop — নির্দিষ্ট সংখ্যক বার বা কোনো sequence-এর প্রতিটা item-এর জন্য চলে
2.while loop — যতক্ষণ না condition False হয়, ততক্ষণ চলতেই থাকে
"""

#  range() Function
# Loop-এর সাথে range() খুবই common ভাবে ব্যবহার হয়। এটা একটা sequence of numbers তৈরি করে।

"""
নিয়ম: range(start, stop, step)
start — কোথা থেকে শুরু (default 0)
stop — কোথায় শেষ (এই সংখ্যাটা বাদ যায়)
step — কত করে বাড়বে/কমবে (default 1)
"""
print(list(range(5)))          # 0 theke 4 porjonto
print(list(range(1, 6)))       # 1 theke 5 porjonto
print(list(range(0, 10, 2)))   # 0 theke 9, 2 kore skip
print(list(range(10, 0, -1)))  # 10 theke 1, ulta dike


# 🔹 for Loop

# 1. range() দিয়ে for loop
for i in range(5):
    print(i)

# 2. String-এর উপর for loop
name="mojahid"

for letter in name:
    print(letter)



#3.List-এর উপর for loop
fruits = ["Apple", "Mango", "Banana"]
for fruit in fruits:
    print(fruit)


# 4.Nested for loop (একটার ভেতরে আরেকটা)
for i in range(3):
    for j in range(3):
        print(f"i= {i} and j={j} ")



"""
while Loop:
যতক্ষণ condition True থাকে, ততক্ষণ loop চলতেই থাকে। for loop-এ আমরা জানি কতবার চলবে,
 কিন্তু while loop-এ কতবার চলবে সেটা condition-এর উপর নির্ভর করে।
"""

count=1
while count <=5:
    print(count)
    count=count+1


"""
for vs while — কখন কোনটা ব্যবহার করব?
কতবার loop চলবে জানা আছে	         for loop
কতবার চলবে জানা নেই, condition-নির্ভর	while loop
List/String-এর প্রতিটা item নিয়ে কাজ	  for loop
User input না দেওয়া পর্যন্ত চালিয়ে যাওয়া    while loop
"""