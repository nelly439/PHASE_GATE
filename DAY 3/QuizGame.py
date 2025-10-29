import random

questions = [
    {"question": "What is the capital of France?", "answer": "Paris"},
    {"question": "What is the name of the first president in nigeria", "answer": "President Nnamdi Azikwe "},
    {"question": "What is 100 + 100?", "answer": "200"},
    {"question": "When did nigeria gain independence?", "answer": "1960"}
]

score = 0
num_of_questions = 4

question = random.sample(questions, num_of_questions)

for questions in question:
    print(questions["question"])
    answer = input("Your answer: ")
    if answer.lower() == questions["answer"].lower():
        print("Correct!")
        score += 1
    else:
        print(f"Wrong. The correct answer was: {questions['answer']}")

	if answer.isdigit():
	print("invalid input!!!")

print(f"Your score: {score}/{num_of_questions}")

			











