"""
Day 1: Welcome to the Python refreshing course
Numbers, Arithmetic, and Printing to the Console
Division is performed using the / operator, but when performing division the result is always a float. It doesn’t matter if both of the numbers are integers, or if the result would usually be a whole number

"""

q = -4.0002
a = 1111 + q
print(a)
b = a - 3.121
print("b is ",b)
c = a - b
print(c)
print(4.0202)
print(-2.0002)
print(-3.0002)
print(2/4)
print(5 * 3 - 6 + 2 / 4) #BODMAS    15 - 5.5 = 9.5
print((4 - 5) * (5 + 3) / 2) #BODMAS --> ( -1 * 8 / 2 ) =  -1 * 4  = -4 
#calc area of circle  a = pi * r ** 2
pi = 3.141
r = 5
area = pi * r * r
print("area of circle =", area) # print(3.141 * 5 ** 2) or  print(3.141 * pow(5, 2))
# Calculate and print the number of days, weeks, and months in 27 years.
# Don’t worry about leap years!

currentYear = 2026
years = 27
days = years * 365
weeks = days / 7
months = years * 12
print("Days:", days)
print("Weeks:", weeks)
print("Months:", months)