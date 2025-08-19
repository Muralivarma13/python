def amstrong_number (num):
    actual_num=num
    length = len(str (num))
    result=0
    while num>0:
        res = num % 10
        result=result + res ** length
        num = num//10
    if actual_num == result:
        return 'amstrong number'
    else:
        return 'not a amstrong number'


print(amstrong_number (153))
print(amstrong_number(1713))       
