from llm import call_llm

def evaluate_prompt(prompt: str, test_cases: list) -> float:
    correct = 0

    for case in test_cases:
        full_prompt = f"{prompt}\n\nInput:\n{case['input']}"
        output = call_llm(full_prompt)

        if case["expected_output"].lower() in output.lower():
            correct += 1

    return correct / len(test_cases)