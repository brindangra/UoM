import re
fhand = open('regex_sum_2359846.txt')
sum = 0
for line in fhand:
    list = re.findall('[0-9]+',line)
    if len(list)>0 :
        for li in list:
            sum = sum + int(li)
print(sum)
