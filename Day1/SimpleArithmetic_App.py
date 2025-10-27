import SimpleArithmeticapp_Function
import random
menu = """
	SIMPLE ARITHMETIC APP
1 -> Press button to enter questions

"""
print(menu)
choice = input("Enter choice: ")

questions = 0
answer = 0
random.randint(menu = 1)
while menu <= 10 :
	match choice:
		case "1":
			SimpleArithmeticapp_Function.generate_random_number(questions,answer)

	




