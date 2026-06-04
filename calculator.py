# 1- input first number
first_number= int(input("enter first number:  "))

# 2- input operation type
operation =  input ("enter operation type: ")

# 3- input second number
second_number = int(input ("enter second number: "))

# 4- print the result

if	operation == "+" :  
	print( first_number + second_number )
elif 	operation == "-" :
	print( first_number - second_number )
elif	operation == "/":
	print( first_number / second_number )
else:
	print(first_number * second_number)

