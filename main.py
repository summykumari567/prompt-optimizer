from optimizer import PromptOptimizer

task_description = "Classify text as Positive or Negative sentiment."

test_cases = [
    {"input": "I love this product", "expected_output": "Positive"},
    {"input": "This is terrible", "expected_output": "Negative"},
    {"input": "Amazing experience", "expected_output": "Positive"},
    {"input": "Worst service ever", "expected_output": "Negative"},
]

agent = PromptOptimizer(
    task_description=task_description,
    test_cases=test_cases,
    n_iterations=5
)

result = agent.run()

print("\n--- FINAL OUTPUT ---")
print("Optimal Prompt:\n", result["optimal_prompt"])
print("Scores:", result["iteration_scores"])
print("Analysis:", result["improvement_analysis"])