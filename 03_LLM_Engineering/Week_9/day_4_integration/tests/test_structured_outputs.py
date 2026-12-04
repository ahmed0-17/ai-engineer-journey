from datetime import date
import pytest
from pathlib import Path
import sys
DAY_3_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "day_1,2,3_prompt_processing"
)

sys.path.insert(0, str(DAY_3_PATH))

from structured_outputs import TaskRecommendation, TaskPriority


def test_valid_task_recommendation():

    task = TaskRecommendation(
        title="Build AI Chatbot",
        priority="High",
        deadline="2026-12-20",
        description="Build a chatbot using an LLM API."
    )

    assert task.title == "Build AI Chatbot"
    assert task.priority == TaskPriority.HIGH
    assert task.deadline == date(2026, 12, 20)



def test_invalid_priority():

    with pytest.raises(ValueError):
        TaskRecommendation(
            title="Build AI Chatbot",
            priority="Urgent",
            deadline="2026-12-20",
            description="Build a chatbot using an LLM API."
        )    



def test_missing_required_field():

    with pytest.raises(ValueError):
        TaskRecommendation(
            title="Build AI Chatbot",
            priority="High",
            deadline="2026-12-20"
        )



def test_invalid_deadline():

    with pytest.raises(ValueError):
        TaskRecommendation(
            title="Build AI Chatbot",
            priority="High",
            deadline="not-a-date",
            description="Build a chatbot using an LLM API."
        )



def test_title_minimum_length():

    with pytest.raises(ValueError):
        TaskRecommendation(
            title="AI",
            priority="High",
            deadline="2026-12-20",
            description="Build a chatbot using an LLM API."
        )        




