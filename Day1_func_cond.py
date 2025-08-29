# conditional statement
def checkCondition(val):
    if val<50:
        return "is less than 50"
    elif val>=50 and val<=100:
        return 'range is 50 to 100'
    elif val>100:
        return 'value is above 100'
print(checkCondition(66))
print(checkCondition(30))
print(checkCondition(50))
print(checkCondition(100))


age = 20
res = 'yes' if age>18 else 'no'
print(res)
age = 10
res = True if age>18 else False
print(res)
