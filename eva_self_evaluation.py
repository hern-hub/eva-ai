
from datetime import datetime


class EVASelfEvaluation:

    def __init__(self):
        self.reports = []

    def evaluate(self, knowledge, errors, completed_tasks):

        score = max(
            0,
            min(100, knowledge * 2
                + completed_tasks * 5
                - errors * 10)
        )

        if score >= 80:
            status = "Excellent"
        elif score >= 50:
            status = "Developing"
        else:
            status = "Needs improvement"

        report = {
            "date": datetime.now().isoformat(),
            "knowledge": knowledge,
            "errors": errors,
            "completed_tasks": completed_tasks,
            "score": score,
            "status": status
        }

        self.reports.append(report)

        return report

    def history(self):
        return self.reports


if __name__ == "__main__":

    eva = EVASelfEvaluation()

    print(eva.evaluate(
        knowledge=20,
        errors=1,
        completed_tasks=5
    ))
