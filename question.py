import random
class Question:
    def __init__(self, question_text, wrong_answers, right_answer):
        self.question_text = question_text
        self.wrong_answers = wrong_answers
        self.right_answer = right_answer
        self.answers = self._randomize_answers()

    def _randomize_answers(self):
        answers = self.wrong_answers.copy()
        answers.append(self.right_answer)
        random.shuffle(answers)
        answers_dict = {}
        for i in range(len(answers)):
            answers_dict[str(i + 1)] = answers[i]
            if answers[i] == self.right_answer:
                self.right_answer_index = str(i + 1)
        return answers_dict


    def show_question(self):
        print(self.question_text)
        print("Possible answers:")
        for index, answer in self.answers.items():
            print(str(index)+". "+answer)

    def check_answer(self, user_choice):
        if user_choice == self.right_answer_index:
            return "correct"
        elif user_choice in self.answers.keys():
            return "incorrect"
        else:
            return "invalid"
    
    