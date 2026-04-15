from quiz_loader import QuizLoader
class Game:
    def __init__(self):
        self.quiz = None
        self.quiz_loader = QuizLoader()

    def show_welcome_message(self):
        print("Welcome to the Quiz Game!")

    def show_goodbye_message(self):
        print("Thank you for playing the Quiz Game. Goodbye!")
    
    def show_main_menu(self):
        print("1. Start Quiz")
        print("2. Choose Defualt Quiz File")  
        print("0. Exit")
    
    def get_user_choice(self):
        choice = input("Please enter your choice: ")
        return choice
    
    def start_quiz(self):
        print("Starting the quiz...")
        self.quiz = self.quiz_loader.load_quiz()
        while True:
            question = self.quiz.next_question()
            print('-----------------------------')
            if question is None:
                print("Quiz completed!")
                print("You've answered "+str(self.quiz.score)+" out of "+str(len(self.quiz.questions))+" questions correctly.")
                print("Your score: "+str(self.quiz.percentage_score())+"%")
                print('-----------------------------')
                break
            print("Question "+str(self.quiz.current_question_index)+"/"+str(len(self.quiz.questions))+":")
            question.show_question()
            print("Enter the number of your answer: ")
            answer_status = 'invalid'
            while answer_status == 'invalid':
                user_choice = input()
                answer_status = self.quiz.answer(user_choice)
                if answer_status == "correct":
                    print("Correct!")
                elif answer_status == "incorrect":
                    print("Incorrect! The correct answer was: "+str(question.right_answer))
                elif answer_status == "invalid":
                    print("Invalid choice. Please enter a valid answer number:")
    
    def choose_default_quiz_file(self):
        self.quiz_loader.refresh_default_quiz_file_path()
        default_quiz_file_path = self.quiz_loader.quiz_file_path
        print("Current default quiz file path: "+default_quiz_file_path)
        new_file_path = input("Enter new quiz file path: ")
        success = self.quiz_loader.set_questions_file_path(new_file_path)
        if success:
            print("Default quiz file path updated successfully.")
        else:
            print("Failed to update default quiz file path.")

    def run(self):
        self.show_welcome_message()
        while True:
            self.show_main_menu()
            choice = self.get_user_choice()
            if choice == '1':
                self.start_quiz()
            elif choice == '2':
                self.choose_default_quiz_file()
            elif choice == '0':
                self.show_goodbye_message()
                break
            else:
                print("Invalid choice. Please try again.")