"""
🔹 Loop Control Statements
কখনো কখনো আমরা loop-কে normal ভাবে শেষ হতে না দিয়ে মাঝপথে থামাতে চাই, বা কোনো নির্দিষ্ট iteration skip করতে চাই।
এর জন্য তিনটা keyword ব্যবহার হয়:

break	    loop সম্পূর্ণভাবে থামিয়ে দেয়
continue	বর্তমান iteration skip করে পরেরটায় চলে যায়
pass	    কিছুই করে না, শুধু placeholder হিসেবে থাকে

"""

# 1.break Statement
# break এলে loop সাথে সাথে থেমে যায়, বাকি iteration আর চলে না — even যদি condition এখনো True থাকে।

for i in range(1,11):
    if(i==5):
        break

    print(i)


# 2.continue Statement
# continue এলে loop থেমে যায় না, শুধু বর্তমান iteration-টা skip করে সরাসরি পরের iteration-এ চলে যায়।

for i in range(1,6):
    if(i==3):
        continue

    print(i)  # when i=3,it does not print


"""
3.pass Statement
pass মানে "কিছু করো না" — এটা শুধু একটা placeholder, 
যখন syntax-এর জন্য কোনো code দরকার কিন্তু এখনো লজিক লেখা হয়নি।
"""

for i in range(1,6):
    if(i==3):
        pass

    print(i)