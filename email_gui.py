import tkinter as tk
from tkinter import messagebox
import pickle
import re
import nltk
from nltk.corpus import stopwords

model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

nltk.download('stopwords')

def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [word for word in words if word not in stopwords.words("english")]
    return " ".join(words)

def predict_email(email):
    cleaned = clean_text(email)
    vector = vectorizer.transform([cleaned])
    prediction = model.predict(vector)[0]
    return prediction

def check_spam():
    email = entry.get("1.0", "end-1c")
    if email.strip() == "":
        messagebox.showwarning("Warning", "Please enter an email text.")
        return
    result = predict_email(email)
    messagebox.showinfo("Prediction", f"The email is: {result.upper()}")

root = tk.Tk()
root.title("Email Spam Detection System")
root.geometry("450x350")
root.resizable(False, False)

label = tk.Label(root, text="Enter Email Text Below:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Text(root, height=10, width=50, font=("Arial", 11))
entry.pack()

button = tk.Button(root, text="Check Spam", font=("Arial", 12, "bold"), command=check_spam)
button.pack(pady=15)

root.mainloop()
