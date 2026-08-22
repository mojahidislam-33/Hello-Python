"""
Conditional Statements (শর্তসাপেক্ষ বিবৃতি)
Conditional Statement দিয়ে আমরা প্রোগ্রামকে বলি — "যদি এই শর্ত পূরণ হয়, তাহলে এই কাজ করো,
নাহলে অন্য কাজ করো।" এটাই প্রোগ্রামিং-এর decision-making system।
"""


"""1. Simple if Statement
শুধু condition True হলে কোড রান হবে, False হলে কিছুই হবে না।"""

age=20
if age>=18 :
    print("you are eligible for vote")


"""
⚠️ খুবই গুরুত্বপূর্ণ: Python-এ if-এর নিচে থাকা code অবশ্যই indent (৪টা space বা এক Tab) করে লিখতে হবে। 
এটাই Python-এর নিয়ম — code block বোঝানোর জন্য curly bracket {} না, বরং indentation ব্যবহার করা হয়।
"""
age = 15
if age >= 18:
    print("Vote dite parbe")   # eta indent kora, if-er vitore
print("Program shesh")          # eta indent kora na, tai always run hobe

"""
2. if-else Statement
Condition True হলে একটা কাজ, False হলে আরেকটা কাজ
 — দুইটার মধ্যে একটা অবশ্যই রান হবে।
"""

number=20
if number>25:
    print("this number is greater than 25")
else:
    print("this number is less than 25")


"""
3. if-elif-else Statement
যখন একাধিক শর্ত চেক করতে হয়, তখন elif (else if) ব্যবহার করা হয়। উপর থেকে নিচে ক্রমান্বয়ে চেক হয়,
 যেই condition প্রথম True হয় সেটার কাজ রান হয়ে বাকিগুলো skip হয়ে যায়।
"""
marks = 75

if marks >= 80:
    print("Grade: A+")
elif marks >= 70:
    print("Grade: A")
elif marks >= 60:
    print("Grade: A-")
elif marks >= 50:
    print("Grade: B")
else:
    print("Grade: Fail")


"""
4. Nested if (একটার ভেতরে আরেকটা if)
একটা if এর ভেতরে আরেকটা if বসানো যায়, 
যখন প্রথম শর্ত পূরণ হলে তার ভেতরে আরও একটা শর্ত চেক করতে হয়।
"""
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Vote dite parbe")
    else:
        print("NID card lagbe vote dite")
else:
    print("Boyosh kom, vote dite parba na")



"""
5. Logical Operator দিয়ে একাধিক শর্ত একসাথে চেক করা
আগের টপিকে শেখা and, or, not এখানে খুব কাজে লাগে,
 nested if না করেও একসাথে multiple condition চেক করা যায়।
"""
age = 20
has_id = True

if age >= 18 and has_id:
    print("Vote dite parbe")
else:
    print("Vote dite parba na")



"""
6. Ternary Operator (One-line if-else)
ছোট condition-এর জন্য এক লাইনেই if-else লেখা যায়। এটা code-কে ছোট ও readable বানায়।
"""

age=20
status = "Adult" if age>=18 else "Minor"
print(status)