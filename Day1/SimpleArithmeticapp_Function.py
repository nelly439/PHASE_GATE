import random


def get_random_number():
	score = 0
	num_of_questions = 10
	for number in range(num_of_questions):

		number1 = random.randint(1, 100)
		number2 = random.randint(1, number1)

		result = number1 - number2
		attempts = 0

		while attempts < 2:
			answer = int(input(f"{number + 1}: what is   {number1} - {number2} = " ))

			if answer == result:
				print("correct")
				score += 1
				break
			
			else:
				print("wrong answer try again later")
				attempts += 1
	

			if attempts == 2:
				print(f"the correct answer is {result}")	

		print(f"Your final score is {score} out of {num_of_questions}")			



result = get_random_number();
print(result);




	
	




		
