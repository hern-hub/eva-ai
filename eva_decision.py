
class EVADecision:

    def evaluate(self, goal, benefit, risk, difficulty):

        score = benefit - risk - difficulty

        if score >= 7:
            priority = "High"
        elif score >= 3:
            priority = "Medium"
        else:
            priority = "Low"

        return {
            "goal": goal,
            "score": score,
            "priority": priority,
            "recommendation": self.recommend(priority)
        }

    def recommend(self, priority):

        if priority == "High":
            return "Prepare an action plan."

        if priority == "Medium":
            return "Collect more information."

        return "Review the goal before proceeding."


if __name__ == "__main__":

    decision = EVADecision()

    result = decision.evaluate(
        goal="Improve EVA learning",
        benefit=10,
        risk=1,
        difficulty=1
    )

    print(result)
