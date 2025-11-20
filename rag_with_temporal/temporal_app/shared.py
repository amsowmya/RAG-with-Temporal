from dataclasses import dataclass


@dataclass
class AnswerInput:
    question: str 
    context: str