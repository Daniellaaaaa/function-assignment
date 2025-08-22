# Question 2 
# To return the number of vowels that appear

def count_vowels(texts, vowels="aeiou"):
	dict_1={}
	count=0
	for text in texts:
		if text in vowels:
			count+=1
			if text in dict_1:
				dict_1[text]+=1
			else:
				dict_1[text]=1
			
	dict_2=list(dict_1.keys())
	dict_3=len(dict_2)

	return f"Number of vowels: {dict_3}"	

x=count_vowels("Python is fun")
print(x)


'''
#To return how often a particular vowel appears

def count_vowels(texts, vowels="aeiou"):
	count=0
	for text in texts:
		if text in vowels:
			count+=1
					
	return f"Number of vowels: {count}"	



x=count_vowels("Python is fun")
print(x)
'''
