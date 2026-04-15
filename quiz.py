import random
class Quiz:
    def __init__(self, questions):
        self.questions = questions.copy()
        random.shuffle(self.questions)
        self.score = 0
        self.current_question_index = 0
    

    def next_question(self):
        if self.has_more_questions():
            question = self.questions[self.current_question_index]
            self.current_question_index += 1
            return question
        else:
            return None

    def answer(self, user_answer):
        current_question = self.questions[self.current_question_index - 1]
        answer_status = current_question.check_answer(user_answer)
        if answer_status == "correct":
            self.score += 1
            return True
        return answer_status
        

    def get_score(self):
        return self.score
    
    def percentage_score(self):
        if self.current_question_index == 0:
            return 0
        return (self.score / self.current_question_index) * 100
    
    def has_more_questions(self):
        return self.current_question_index < len(self.questions)