print(3.5E5)    #Exponent to the power of 10
print(0o123)    #Octal
print(111_111)  #underscores are legal to seperate digits
print(0x123)    #Hexadecimal
print(6.62607E-34) #Planck's constant
print(2**2**3)  #Right-sided binding
print(2*3%5)    #Left-sided binding comparing equal operators
print((5*((25%13)+100)/(2*13))//2)



# String slice, first character at index 0

time = "12:45 "
print(f"hour {time[:2]}")
print("minutes " + time[3:])
print (f"colon {time[2:-3]}")   #Negative index starts at the end of the string 

print(time.strip())             #remove the whitespaces
print(time.split(':'))          #split the string into 2 substrings via a given seperator
print(time.split('2'))          
