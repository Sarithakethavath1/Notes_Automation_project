import random


def generate_note():

    titles = [
        "Automation Note",
        "Performance Testing",
        "Hybrid Testing"
    ]

    descriptions = [
        "Generated using MCP",
        "Generated dynamically",
        "AI based test data"
    ]

    return {

        "title": random.choice(titles),

        "description": random.choice(descriptions)
    }