
# history.py

import json
import os
from datetime import datetime


class ContentHistory:

    def __init__(self):
        self.history = []
        self.load_history()

    def get_last_content(self):

        if not self.history:
            return None

        return self.history[-1]

    def add_content(self, content_type, topic, output):

        entry = {
            "type": content_type,
            "topic": topic,
            "output": output,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.history.append(entry)

    def view_history(self):

        if not self.history:
            print("\nNo content history available.")
            return

        print("\n========== CONTENT HISTORY ==========")

        for item in self.history:

            print("\nType:", item["type"])
            print("Topic:", item["topic"])
            print("Output:", item["output"])
            print("Timestamp:", item["timestamp"])

        print("=====================================")

    def save_history(self):

        with open("history.json", "w", encoding="utf-8") as file:
            json.dump(self.history, file, indent=4)

        print("\nHistory saved successfully!")

    def load_history(self):

        if os.path.exists("history.json"):

            with open("history.json", "r", encoding="utf-8") as file:
                self.history = json.load(file)
