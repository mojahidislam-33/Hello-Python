"""
Logical Operators (যৌক্তিক অপারেটর)
Logical Operator ব্যবহার করা হয় একাধিক condition (শর্ত) একসাথে চেক করার জন্য।
এটা সবসময় True অথবা False রিটার্ন করে।

Python-এ তিনটা logical operator আছে:
and	-->           দুইটা condition-ই True হলে True
or	-->           যেকোনো একটা condition True হলেই True
not	condition-->  কে উল্টে দেয় (True → False, False → True)

কিন্তু তার আগে জানা দরকার — Comparison Operators, কারণ এগুলো দিয়েই আমরা condition বানাই।
আগে একটু Comparison Operators দেখে নিই
==	সমান কিনা
!=	সমান না কিনা
>	বড় কিনা
<	ছোট কিনা
>=	বড় বা সমান কিনা
<=	ছোট বা সমান কিনা

"""

age = 20

print(age == 20)   # True
print(age != 18)   # True
print(age > 18)     # True
print(age < 18)     # False


"""
1. and Operator
দুইটা condition-ই সত্যি (True) হলে তবেই পুরো ফলাফল True হবে। একটাও False হলে পুরোটা False।
"""
age = 20
has_id = True

print(age >= 18 and has_id == True)    # output:True


"""
2. or Operator
দুইটার মধ্যে যেকোনো একটা condition সত্যি হলেই পুরো ফলাফল True হয়ে যায়।
 শুধু দুইটাই False হলে ফলাফল False হয়।
"""
has_cash = False
has_card = True

print(has_cash or has_card)   # True


"""
3. not Operator
কোনো condition-এর উল্টা মান রিটার্ন করে। True হলে False, False হলে True।
"""

is_rainning=False
print( not is_rainning)    # True

# 4.একাধিক Logical Operator একসাথে ব্যবহার

age=25
income=30000
has_job=True

#Eligibility check for loan
if age >= 18 and age <= 60 and has_job and income >= 20000:
    print("Eligible for loan")
else:
    print("Not eligible for loan")


"""
Bonus: Short-Circuit Evaluation
Python "smart" ভাবে check করে — and-এ প্রথমটা False হলে দ্বিতীয়টা আর check করে না। 
or-এ প্রথমটা True হলে দ্বিতীয়টা আর check করে না। এটা code-কে efficient বানায়।
"""
def check():
    print("Eta call hoyeche")
    return True

print(False and check())   # check() call e hobe na, output shudhu: False
