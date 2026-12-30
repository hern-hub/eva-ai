
import json
import os
from datetime import datetime

class EVACore:

    def __init__(self):
        self.name = "EVA"
        self.version = "0.1.0"
        self.memory_file = "eva_memory.json"
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r", encoding="utf-8") as file:
                return json.load(file)
        return []

    def save_memory(self):
        with open(self.memory_file, "w", encoding="utf-8") as file:
            json.dump(self.memory, file, indent=4, ensure_ascii=False)

    def remember(self, information):
        entry = {
            "information": information,
            "date": datetime.now().isoformat()
        }
        self.memory.append(entry)
        self.save_memory()
        return "Information saved."

    def think(self, task):
        return {
            "system": self.name,
            "task": task,
            "status": "Task received",
            "timestamp": datetime.now().isoformat()
        }

    def status(self):
        return {
            "name": self.name,
            "version": self.version,
            "memory_entries": len(self.memory),
            "status": "Operational"
        }


if __name__ == "__main__":
    eva = EVACore()

    print("EVA CORE INITIALIZED")
    print(eva.status())
    print(eva.think("Start continuous development"))
