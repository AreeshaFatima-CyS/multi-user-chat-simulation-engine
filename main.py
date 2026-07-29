import threading
import time
import json
import random
import os
from datetime import datetime

LOG_FILE = "chat_log.json"
lock = threading.Lock()


class ChatRoom:
    def __init__(self):
        self.users = []
        self.messages = []
        self.load_log()

    def load_log(self):
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r") as f:
                try:
                    self.messages = json.load(f)
                except json.JSONDecodeError:
                    self.messages = []

    def save_log(self):
        with open(LOG_FILE, "w") as f:
            json.dump(self.messages, f, indent=2)

    def add_user(self, name):
        if name in self.users:
            print(f"{name} is already in the room.")
            return
        self.users.append(name)
        print(f"{name} joined the chat.")

    def post_message(self, sender, text, target=None):
        if sender not in self.users:
            print("That user hasn't joined yet.")
            return
        entry = {
            "from": sender,
            "to": target if target else "everyone",
            "text": text,
            "time": datetime.now().strftime("%H:%M:%S")
        }
        with lock:
            self.messages.append(entry)
            self.save_log()
        if target:
            print(f"[{entry['time']}] {sender} -> {target}: {text}")
        else:
            print(f"[{entry['time']}] {sender} (to everyone): {text}")

    def show_history(self):
        if not self.messages:
            print("No messages yet.")
            return
        for m in self.messages[-20:]:
            print(f"[{m['time']}] {m['from']} -> {m['to']}: {m['text']}")


SAMPLE_LINES = [
    "hey, anyone around?",
    "just finished setting things up",
    "did you see the update?",
    "lol that's funny",
    "give me a sec, brb",
    "sounds good to me",
    "not sure, let me check",
    "thanks!",
]


def fake_user_worker(room, username, rounds):
    for _ in range(rounds):
        time.sleep(random.uniform(0.3, 1.2))
        room.post_message(username, random.choice(SAMPLE_LINES))


def run_simulation(room):
    if len(room.users) < 2:
        print("Add at least two users before starting a simulation.")
        return
    rounds = 3
    threads = []
    for u in room.users:
        t = threading.Thread(target=fake_user_worker, args=(room, u, rounds))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("Simulation finished.")


def menu():
    room = ChatRoom()
    while True:
        print("\n--- Chat Engine ---")
        print("1. Add user")
        print("2. Start chat simulation")
        print("3. Send message")
        print("4. View chat history")
        print("5. Exit")
        choice = input("Pick an option: ").strip()

        if choice == "1":
            name = input("Username: ").strip()
            if name:
                room.add_user(name)
        elif choice == "2":
            run_simulation(room)
        elif choice == "3":
            if not room.users:
                print("No users yet, add one first.")
                continue
            print("Current users:", ", ".join(room.users))
            sender = input("Send as: ").strip()
            target = input("Send to (leave blank for everyone): ").strip()
            text = input("Message: ").strip()
            if text:
                room.post_message(sender, text, target if target else None)
        elif choice == "4":
            room.show_history()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Not a valid option, try again.")


if __name__ == "__main__":
    menu()