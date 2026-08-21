"""
Type Conversion (ডেটা টাইপ রূপান্তর)
Type Conversion মানে হলো — এক data type-এর value-কে আরেক data type-এ পরিবর্তন করা।
যেমন string-কে int-এ, int-কে float-এ ইত্যাদি।
এটা দুই ধরনের হয়:
Implicit Conversion — Python নিজে থেকেই করে দেয়
Explicit Conversion — আমরা নিজেরা function ব্যবহার করে করি
"""



# Implicit Type Conversion (স্বয়ংক্রিয়)

# যখন দুইটা ভিন্ন type-এর মধ্যে operation হয়, Python নিজে থেকেই একটাকে অন্যটার সাথে মানানসই করে নেয়
#  — কোনো data loss ছাড়া।

num_int=10
num_float=2.5

result= num_int + num_float
print("result is:", result ,type (result))

#এখানে Python নিজে থেকেই int-কে float-এ convert করে নিয়েছে, কারণ float বেশি precise।


# Explicit Type Conversion (নিজে করে দেওয়া)

# আমরা নিজেরা function ব্যবহার করে data type পরিবর্তন করি। এর জন্য কিছু common function:

"""
int()	int-এ রূপান্তর
float()	float-এ রূপান্তর
str()	string-এ রূপান্তর
bool()	boolean-এ রূপান্তর
"""

# int() — অন্য টাইপকে int-এ রূপান্তর
a = "25"
b = float(30.9)

print(int(a))        # string theke int
print(int(b))         # float theke int (decimal part baad jabe)


# float() — অন্য টাইপকে float-এ রূপান্তর
x = "10.5"
y = 7

print(float(x))  # string to float
print(float(y))  # int to float


# str() — অন্য টাইপকে string-এ রূপান্তর
age = 24
message = "I am  " + str(age) + " years old!"
print(message , type(message))


# bool() — অন্য টাইপকে boolean-এ রূপান্তর
"""
Python-এ কিছু value কে "Falsy" (মিথ্যা) আর বাকিগুলোকে "Truthy" (সত্য) ধরা হয়:
Falsy values: 0, 0.0, "" (empty string), None, [], {}, False
বাকি সবকিছু Truthy 
"""
print(bool(0))         # False
print(bool(5))          # True
print(bool(""))         # False
print(bool("Hello"))    # True
print(bool([]))         # False
print(bool([1, 2]))     # True