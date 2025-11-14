# طلب إدخال رقمين من المستخدم
num1 = float(input("أدخل الرقم الأول: "))
num2 = float(input("أدخل الرقم الثاني: "))

# طلب اختيار العملية
print("اختر العملية:")
print("+ للجمع")
print("- للطرح")
print("* للضرب")
print("/ للقسمة")

operation = input("أدخل العملية: ")

# تنفيذ العملية باستخدام if / elif / else
if operation == "+":
    result = num1 + num2
    print("الناتج =", result)

elif operation == "-":
    result = num1 - num2
    print("الناتج =", result)

elif operation == "*":
    result = num1 * num2
    print("الناتج =", result)

elif operation == "/":
        result = num1 / num2
        print("الناتج =", result)

else:
    print("عملية غير صحيحة!")

# مقارنة الرقمين
if num1 > num2:
    print("الرقم الأول أكبر من الرقم الثاني")
elif num1 < num2:
    print("الرقم الأول أصغر من الرقم الثاني")
else:
    print("الرقمان متساويان")