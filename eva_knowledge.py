
import json
import os
from datetime import datetime


class EVAKnowledge:

    def __init__(self):
        self.file = "eva_knowledge.json"
        self.knowledge = self.load()

    def load(self):
        if os.path.exists(self.file):
            with open(self.file, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save(self):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(
                self.knowledge,
                f,
                indent=4,
                ensure_ascii=False
            )

    def add(self, topic, information, source):
        entry = {
            "topic": topic,
            "information": information,
            "source": source,
            "date": datetime.now().isoformat(),
            "verified": False
        }

        self.knowledge.append(entry)
        self.save()

        return "Knowledge added."

    def search(self, keyword):
        return [
            item for item in self.knowledge
            if keyword.lower() in (
                item["topic"] + " " + item["information"]
            ).lower()
        ]

    def count(self):
        return len(self.knowledge)


if __name__ == "__main__":
    database = EVAKnowledge()

    print("EVA KNOWLEDGE DATABASE READY")
    print("Knowledge entries:", database.count())
