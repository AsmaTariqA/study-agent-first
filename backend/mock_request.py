def fake_ai_response(prompt: str) -> str:
    print("The application received this prompt:")
    print(prompt)

    return (
        "A study planner organises tasks "
        "using deadlines, duration, and priority."
    )


answer = fake_ai_response(
    "Explain what a study planner does hehe."
)

print("\nModel-like response:")
print(answer)