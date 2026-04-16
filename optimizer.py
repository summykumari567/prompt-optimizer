from llm import call_llm
from evaluator import evaluate_prompt


class PromptOptimizer:
    def __init__(self, task_description, test_cases, n_iterations=5):
        self.task_description = task_description
        self.test_cases = test_cases
        self.n_iterations = n_iterations
        self.history = []

    def generate_initial_prompt(self):
        return f"Perform the following task:\n{self.task_description}"

    def improve_prompt(self, current_prompt, feedback):
        improvement_prompt = f"""
You are a prompt engineer.

Current Prompt:
{current_prompt}

Feedback:
{feedback}

Improve the prompt to perform better.
"""
        return call_llm(improvement_prompt)

    def analyze_failures(self, prompt):
        analysis_prompt = f"""
Analyze why this prompt is failing on some cases:

Prompt:
{prompt}

Suggest improvements.
"""
        return call_llm(analysis_prompt)

    def run(self):
        prompt = self.generate_initial_prompt()
        best_prompt = prompt
        best_score = 0

        for i in range(self.n_iterations):
            score = evaluate_prompt(prompt, self.test_cases)
            self.history.append(score)

            print(f"Iteration {i+1}: Score = {score:.2f}")

            if score > best_score:
                best_score = score
                best_prompt = prompt

            # Early stopping (plateau detection)
            if len(self.history) >= 2 and abs(self.history[-1] - self.history[-2]) < 0.01:
                print("Plateau detected. Stopping early.")
                break

            feedback = self.analyze_failures(prompt)
            prompt = self.improve_prompt(prompt, feedback)

        return {
            "optimal_prompt": best_prompt,
            "iteration_scores": self.history,
            "improvement_analysis": "Prompt refined using iterative feedback loop"
        }