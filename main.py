#This program checks if the number entered by the user is an Armstrong number or not

num = int(input("Enter a number: "))
og_num = num 
#We convert the number to a string so we can count how many digits it has.
digit_num= len(str(num))

#This variable will collect the sum of each digit raised to a power
sum = 0
#We keep looping while num > 0.
while num > 0: 
    #The % (modulus) operator gives the last digit of the number.
    #Then we cube it (because there are 3 digits total):
    digit = num % 10 
    sum = sum + (digit**digit_num) 
    #Now remove the last digit using integer division (//):
    num = num //10 

    #happens until num = 0, in 153, 3 is removed and 5 becomes the last didgit,
    #  5 is then removed and 1 becomes the last digit,
    #  1 is removed and the num = 0

if sum == og_num: 
    print(og_num, "is an Armstrong number.")
else: 
    print(og_num, "is not an Armstrong number.")
