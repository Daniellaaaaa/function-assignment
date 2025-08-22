# Question 5
def check_password_strength(pwd):
	a_letter=False
	a_digit=False


	if len(pwd) > 10:
		for char in pwd:
			if char >= "0" and char <= "9":
				a_digit=True
			elif (char >= "a" and char <= "z") or (char >= "A" and char <= "Z"):
				a_letter=True	

		if a_letter==True and a_digit==True:		
			return "Strong password"
		elif a_letter==False:
			return "Add atleast one letter."
		elif a_digit==False:
			return "Add atleast one number."		
	elif len(pwd)>=6 and len(pwd)<=10:
		return "Medium"
	elif len(pwd)<6:
		return "Weak"
	else:
		return "Incorrect password"

password=input("Please enter password: ")
x=check_password_strength(password)
print(x)
