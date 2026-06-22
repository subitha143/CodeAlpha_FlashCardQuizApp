import tkinter as tk
import json

# Load flashcards
with open("flashcards.json", "r") as file:
    flashcards = json.load(file)

current = 0

# Show question
def show_question():
    question_label.config(text=flashcards[current]["question"])
    answer_label.config(text="")

# Show answer
def show_answer():
    answer_label.config(text=flashcards[current]["answer"])

# Next card
def next_card():
    global current
    current = (current + 1) % len(flashcards)
    show_question()

# Previous card
def previous_card():
    global current
    current = (current - 1) % len(flashcards)
    show_question()

# Add flashcard
def add_flashcard():
    question = input("Enter Question: ")
    answer = input("Enter Answer: ")

    flashcards.append({
        "question": question,
        "answer": answer
    })

    with open("flashcards.json", "w") as file:
        json.dump(flashcards, file, indent=4)

# Edit flashcard
def edit_flashcard():
    global current

    question = input("New Question: ")
    answer = input("New Answer: ")

    flashcards[current]["question"] = question
    flashcards[current]["answer"] = answer

    with open("flashcards.json", "w") as file:
        json.dump(flashcards, file, indent=4)

    show_question()

# Delete flashcard
def delete_flashcard():
    global current

    if len(flashcards) > 1:
        flashcards.pop(current)

        with open("flashcards.json", "w") as file:
            json.dump(flashcards, file, indent=4)

        current = 0
        show_question()
    else:
        answer_label.config(text="Cannot delete the last flashcard")

# Create window
root = tk.Tk()
root.title("Flashcard Quiz App")
root.geometry("500x400")

# Question Label
question_label = tk.Label(root, text="", font=("Arial", 16))
question_label.pack(pady=20)

# Answer Label
answer_label = tk.Label(root, text="", font=("Arial", 14), fg="blue")
answer_label.pack(pady=10)

# Buttons
show_btn = tk.Button(root, text="Show Answer", command=show_answer)
show_btn.pack(pady=5)

add_btn = tk.Button(root, text="Add Card", command=add_flashcard)
add_btn.pack(pady=5)

edit_btn = tk.Button(root, text="Edit Card", command=edit_flashcard)
edit_btn.pack(pady=5)

delete_btn = tk.Button(root, text="Delete Card", command=delete_flashcard)
delete_btn.pack(pady=5)

# Previous and Next buttons
frame = tk.Frame(root)
frame.pack(pady=20)

prev_btn = tk.Button(frame, text="Previous", command=previous_card)
prev_btn.grid(row=0, column=0, padx=10)

next_btn = tk.Button(frame, text="Next", command=next_card)
next_btn.grid(row=0, column=1, padx=10)

# Show first question
show_question()

# Run app
root.mainloop()
