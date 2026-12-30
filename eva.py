
from eva_core import EVACore
from eva_knowledge import EVAKnowledge
from eva_learning import EVALearning
from eva_decision import EVADecision
from eva_self_evaluation import EVASelfEvaluation


class EVA:

    def __init__(self):
        self.core = EVACore()
        self.knowledge = EVAKnowledge()
        self.learning = EVALearning()
        self.decision = EVADecision()
        self.evaluation = EVASelfEvaluation()

        self.running = True

    def status(self):
        print("\n=== EVA SYSTEM ===")
        print("Version:", self.core.version)
        print("Knowledge:", self.knowledge.count())
        print("Status: Operational")

    def process(self, command):

        if command == "status":
            self.status()

        elif command == "memory":
            print(self.core.memory)

        elif command == "help":
            print("Commands: status, memory, help, exit")

        elif command == "exit":
            self.running = False
            print("EVA shutting down.")

        else:
            print("Unknown command.")

    def run(self):

        print("EVA INITIALIZED")
        print("Welcome to EVA.")

        while self.running:
            command = input("\nYou: ").strip().lower()
            self.process(command)


if __name__ == "__main__":
    eva = EVA()
    eva.run()
