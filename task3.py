# Question 3

def count_even(numbers):
	count=0
	for number in numbers:
		if number % 2==0:
			count+=1
	return f"Even numbers: {count}"		


x=count_even([1, 2, 3, 4, 6])
print(x)
