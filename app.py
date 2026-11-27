import json
import csv
import os
from dotenv import load_dotenv
load_dotenv()
BOT_NAME = os.getenv("BOT_NAME", "ChatBot")
HISTORY_FILE = "chat_history.json"
STUDENT_FILE = "student.csv"
class ChatBot:
    def __init__(self, name):
        self.name = name
        self.chat_history = []
    def add_message(self, role, content):
        message = {
            "role": role,
            "content": content
        }
        self.chat_history.append(message)
        self.save_history()
    def get_reply(self, user_message):
        message = user_message.lower()
        if "hello" in message or "hi" in message:
            return f"Hello! I am {self.name}."
        elif "name" in message:
            return f"My name is {self.name}."
        elif "how are you" in message:
            return "I am fine! How can I help you?"
        elif "student" in message:
            return "I can help you with student information."
        elif "bye" in message:
            return "Goodbye! Have a nice day."
        else:
            return "Sorry, I don't understand that."
    def save_history(self):
        with open(HISTORY_FILE, "w") as file:
            json.dump(self.chat_history, file, indent=4)
    def load_history(self):
        try:
            with open(HISTORY_FILE, "r") as file:
                self.chat_history = json.load(file)
            print("Previous chat history loaded.")
        except FileNotFoundError:
            print("Chat history file not found.")
            print("A new chat history will be created.")
            self.chat_history = []
        except json.JSONDecodeError:
            print("Chat history file is empty or invalid.")
            self.chat_history = []
def student_summary():
    try:
        with open(STUDENT_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            students = list(reader)
            if not students:
                print("No student records found.")
                return
            total_students = len(students)
            marks = [
                float(student["marks"])
                for student in students
            ]
            average_marks = sum(marks) / total_students
            highest_marks = max(marks)
            lowest_marks = min(marks)
            print("\n--- Student Details ---")
            for student in students:
                print(
                    student["name"],
                    "- Roll No:",
                    student["roll_no"],
                    "- Marks:",
                    student["marks"]
                )
            print("\n--- Student Summary ---")
            print("Total Students:", total_students)
            print("Average Marks:", round(average_marks, 2))
            print("Highest Marks:", highest_marks)
            print("Lowest Marks:", lowest_marks)
    except FileNotFoundError:
        print("student.csv file not found.")
    except (ValueError, KeyError):
        print("Please check the marks column in student.csv.")
if __name__ == "__main__":
    bot = ChatBot(BOT_NAME)
    print("\nWelcome to", bot.name)
    print("Type 'bye' to exit.")
    student_summary()
    while True:
        user_message = input("\nYou: ")
        bot.add_message("user", user_message)
        reply = bot.get_reply(user_message)
        print(bot.name + ":", reply)
        bot.add_message("assistant", reply)
        if user_message.lower() == "bye":
            break
    print("\nChat history saved successfully.")