# Data Types (ডেটা টাইপ)
# Data Type মানে হলো — একটা variable-এ কী ধরনের value রাখা হচ্ছে সেটা। 
# Python-এ আমরা type declare করে দেই না, Python নিজে থেকেই বুঝে নেয় 
# value দেখে (একে বলে Dynamic Typing)।
# কোনো variable-এর data type জানতে চাইলে type() function ব্যবহার করা হয়।

#integer type
age=24
print(age, type(age))

#float type
height=5.7
print(height, type(height))

#string type
name="mojahid"
print(name, type(name))

#Boolean type
is_student=True
print(is_student ,type(is_student))


# Complex (complex) — জটিল সংখ্যা
# খুব কম ব্যবহার হয়, কিন্তু জানা ভালো। এখানে j দিয়ে imaginary part বোঝানো হয়।
num= 3 + 5j
print(num , type(num))