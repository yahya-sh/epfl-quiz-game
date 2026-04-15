from question import Question
from quiz import Quiz

class QuizLoader:
    _default_quiz_config_file_path = "quiz_path.txt"

    def __init__(self):
        self.quiz_file_path = self._get_default_quiz_file_path()

    def _get_default_quiz_file_path(self):
        try:
            default_quiz_path_file = open(self._default_quiz_config_file_path)
            default_quiz_file_path = default_quiz_path_file.read().strip()
            default_quiz_path_file.close()
            return default_quiz_file_path
        except:
            return 'quiz.txt'

    def load_quiz(self):
        questions = []
        try:
            quiz_file = open(self.quiz_file_path)
            for line in quiz_file:
                question_text, wrong_answers_str, right_answer = line.strip().split(',,,,')
                wrong_answers = wrong_answers_str.split(';;;;')
                question = Question(question_text, wrong_answers, right_answer)
                questions.append(question)
        except:
            print("Error happened while reading the questions file.")
        
        quiz_file.close()
        return Quiz(questions)
    
    def refresh_default_quiz_file_path(self):
        self.default_quiz_file_path = self._get_default_quiz_file_path()

    def set_questions_file_path(self, file_path):
        self.quiz_file_path = file_path
        try:
            default_quiz_path_file = open(self._default_quiz_config_file_path, 'w')
            default_quiz_path_file.write(file_path)
            default_quiz_path_file.close()
        except:
            return False
        
        return True