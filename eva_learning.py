
from datetime import datetime
from eva_knowledge import EVAKnowledge


class EVALearning:

    def __init__(self):
        self.database = EVAKnowledge()
        self.learning_history = []

    def learn(self, topic, information, source):

        if not topic or not information or not source:
            return "Missing learning information."

        result = self.database.add(
            topic,
            information,
            source
        )

        record = {
            "topic": topic,
            "source": source,
            "date": datetime.now().isoformat(),
            "status": "Unverified"
        }

        self.learning_history.append(record)

        return {
            "result": result,
            "topic": topic,
            "status": "Stored for verification"
        }

    def review(self, topic):

        results = self.database.search(topic)

        return {
            "topic": topic,
            "found": len(results),
            "information": results
        }

    def progress(self):

        return {
            "total_knowledge": self.database.count(),
            "learning_sessions": len(self.learning_history),
            "status": "Active"
        }


if __name__ == "__main__":

    eva = EVALearning()

    print("EVA LEARNING ENGINE INITIALIZED")
    print(eva.progress())
