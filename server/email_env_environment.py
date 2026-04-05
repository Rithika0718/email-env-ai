from ..models import EmailObservation, EmailAction, Reward


class EmailEnvironment:
    def __init__(self):
        self.done = False
        self.email = "I want refund for my order"

    def reset(self):
        self.done = False

        return EmailObservation(
            email_text=self.email,
            sender="user@gmail.com",
            history=[]
        )

    def step(self, action: EmailAction):
        score = 0.0

        if action.category == "billing":
            score += 0.4
        if action.priority == "high":
            score += 0.3
        if action.department == "finance":
            score += 0.3

        self.done = True

        return (
            EmailObservation(
                email_text=self.email,
                sender="user@gmail.com",
                history=[]
            ),
            Reward(score=score),
            self.done,
            {}
        )

    def state(self):
        return {"email": self.email}