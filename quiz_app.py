from tkinter import StringVar
from customtkinter import *

app = CTk()
app.title("Quiz Application")
app.geometry("500x700")

title = CTkLabel(app, text="Quiz Application", font=("Arial", 24, "bold"))
title.pack(pady=20)



#quiz questions
questions = [
    {
        "question": "Who is the current Secretary-General of the United Nations?",
        "options": ["António Guterres", "Ban Ki-moon", "Kofi Annan", "Boutros Boutros-Ghali"],
        "answer": "António Guterres"
    },
    {
        "question": "Which country hosted the 2024 Summer Olympics?",
        "options": ["USA", "France", "Japan", "Brazil"],
        "answer": "France"
    },
    {
        "question": "Which African country recently joined BRICS in 2024?",
        "options": ["Nigeria", "Ethiopia", "Kenya", "South Africa"],
        "answer": "Ethiopia"
    }
]

index = 0
score = 0

selected_option = StringVar(value="")
def show_questions():
    start_button.pack_forget()
    global index
    if index < len(questions):
        q = questions[index]
        question_label.configure(text=q["question"])
        selected_option.set("")  # Clear previous selection

        feed_back_label.configure(text="", fg_color="transparent")  # Clear feedback label
        next_button.pack_forget()
        restart_button.pack_forget()

        for i, option in enumerate(q["options"]):
            option_buttons[i].configure(text=option, 
                                        fg_color ="gray20",
                                        hover_color="gray40",
                                        state = "normal"
                                        )
    else:
        question_label.configure(text=f"Quiz Over! Your score is {score}/{len(questions)}")
        for button in option_buttons:
            button.pack_forget()
        feed_back_label.pack_forget()
        next_button.pack_forget()

        restart_button.pack(pady=20)

def restart_quiz():
    global index, score
    index = 0
    score = 0
    for button in option_buttons:
        button.pack(pady=10)
    feed_back_label.pack(pady=20)
    show_questions()

#function to handle option selection
def option_selected(option_text, btn):
    correct_answer = questions[index]["answer"]
    if option_text == correct_answer:
       feed_back_label.configure(text=" ✅ Correct!",
                                  fg_color="green",
                                  text_color="white"
                                  )
       btn.configure(fg_color="green")
       global score
       score += 1

    else:
       feed_back_label.configure(text=f" ❌ Wrong! Correct answer is: {correct_answer}",
                                  fg_color="red",
                                  text_color="white"
                                  )
       btn.configure(fg_color="red")

    for button in option_buttons:
        button.configure(state="disabled")
    
    next_button.pack(pady=20)


#start quiz button
start_button = CTkButton(app, 
                         text="Start Quiz", 
                         font=("Arial", 18, "bold"), 
                         fg_color="blue",
                          hover_color="darkblue",
                          width=200,
                          height=60,
                          corner_radius=10,
                          command=show_questions
                           )
start_button.pack(pady=200)

question_label = CTkLabel(app, 
                          text="", 
                          font=("Arial", 18, "bold"), 
                          wraplength=400, 
                          justify="center")
question_label.pack(pady=20)    

option_buttons = []
for i in range(4):
    button = CTkButton(app, 
                       text="",
                       font=("Arial", 16, "bold"), 
                       hover_color="blue",
                       width=200,
                       height=50,
                       corner_radius=10,
                       command=lambda opt=i: option_selected(option_buttons[opt].cget("text"), option_buttons[opt])
                       )
    button.pack(pady=10)
    option_buttons.append(button)

feed_back_label = CTkLabel(app, 
                           text="", 
                           font=("Arial", 16,"bold"),
                           width=400,
                           height=40,
                           corner_radius=8,
                           fg_color="transparent",
                           justify="center") 
feed_back_label.pack(pady=20)

def next_question():
    global index
    index += 1
    # if index < len(questions):
    #     show_questions()
    #     feed_back_label.configure(text="")
    show_questions()

        
#next question button
next_button = CTkButton(app,  
                        text="Next Question",
                        font=("Arial", 16, "bold"),
                        fg_color="orange",
                        hover_color="darkorange",
                        width=200,
                        height=50,
                        corner_radius=10,
                        command=next_question
                       )

restart_button = CTkButton(app,
                                   text="Restart Quiz",
                                      font=("Arial", 16, "bold"),
                                        fg_color="green",
                                        hover_color="darkgreen",
                                        width=200,
                                        height=50,
                                        corner_radius=10,
                                        command=restart_quiz
                                      )
app.mainloop()