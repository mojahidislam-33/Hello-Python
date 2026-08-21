# Input (ইউজারের কাছ থেকে ডেটা নেওয়া)
# এতক্ষণ আমরা নিজেরাই variable-এ value বসিয়েছি। কিন্তু বাস্তব প্রোগ্রামে ইউজারের কাছ থেকে data নিতে হয় 
# এর জন্য ব্যবহার হয় input() function।

name= input ("enter your name:")
print("your name is ",name)


#গুরুত্বপূর্ণ বিষয়: input() সবসময় String রিটার্ন করে
age= input("enter your age:")
print(age, type(age))


#তাই সংখ্যা নিয়ে কাজ করতে চাইলে type conversion করতে হয়
Age=input("enter your Age:")
Age = int(Age)   # string theke int-e convert kora hocche
print("your Age is:", Age ,type(Age))


#একই লাইনে সরাসরিও করা যায়
number=int(input("enter any number:"))
print("the number is:",number ,type(number))
