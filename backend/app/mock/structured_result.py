import random

from app.enums import Severity
from app.mock.faker import fake


def build_mock_structured_result() -> dict:
    return {
        "summary": fake.sentence(nb_words=12),
        "goals": [fake.sentence(nb_words=6) for _ in range(random.randint(2, 4))],
        "deliverables": [fake.bs() for _ in range(random.randint(2, 4))],
        "constraints": [fake.sentence(nb_words=5) for _ in range(random.randint(1, 3))],
        "risks": [
            {
                "risk": fake.sentence(nb_words=6),
                "severity": random.choice(list(Severity)),
                "reason": fake.sentence(nb_words=10),
            }
            for _ in range(random.randint(1, 3))
        ],
        "clarifying_questions": [fake.sentence(nb_words=8) for _ in range(random.randint(1, 3))],
        "recommended_next_action": fake.sentence(nb_words=10),
    }
