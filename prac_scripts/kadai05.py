for i in range(1,101):
	A = i % 3
	B = i % 5
	if(A ==0)&(B ==0):
		print("Fizz Buzz")
	elif(A ==0):
		print("Fizz")
	elif(B == 0):
		print("Buzz")
	else:
		print(i)
