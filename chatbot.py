import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# FAQ Data
questions = [
    "What is AI?",
    "What is Python?",
    "What is machine learning?",
    "Who developed Python?",
    "What is chatbot?"
]

answers = [
    "AI stands for Artificial Intelligence.",
    "Python is a programming language.",
    "Machine learning is a branch of AI.",
    "Python was developed by Guido van Rossum.",
    "A chatbot is a software that responds to user questions."
]

# Chatbot Function
def get_response(user_input):
    all_questions = questions + [user_input]

    vectorizer = CountVectorizer().fit_transform(all_questions)
    vectors = vectorizer.toarray()

    similarity = cosine_similarity([vectors[-1]], vectors[:-1])

    index = np.argmax(similarity)

    return answers[index]

# Send Message Function
def send_message():
    user_input = entry.get()

    chat_area.insert(tk.END, "You: " + user_input + "\n")

    response = get_response(user_input)

    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    entry.delete(0, tk.END)

# GUI Window
window = tk.Tk()
window.title("FAQ Chatbot")
window.geometry("500x500")

chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(window, width=40)
entry.pack(padx=10, pady=10, side=tk.LEFT, fill=tk.X, expand=True)

send_button = tk.Button(window, text="Send", command=send_message)
send_button.pack(padx=10, pady=10, side=tk.RIGHT)

window.mainloop()