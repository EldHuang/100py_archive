from data import question_data

class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 1
        self.question_list = question_list
        self.score = 0

    def next_question(self):
        for question in self.question_list:
            user_input = input(f"Q.{self.question_number}: {question.text} (True/False): ")
            self.question_number += 1
            if user_input.lower() == question.answer.lower():
                print("You got it right!")
                self.score += 1
            else:
                print("You're wrong.")
                print(f"The correct answer was {question.answer}")
            print(f"Your Score: {self.score}/{self.question_number-1}")
            print("\n")

        if self.question_number -1 == len(question_data):
            print("You have completed the quiz!")
            print(f"Your final score is {self.score}/{len(question_data)}")
