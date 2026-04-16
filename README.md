# 🚀 Self-Improving Prompt Optimizer Agent

An AI meta-agent that automatically improves prompts using iterative evaluation, feedback, and optimization.

---

## 📌 Overview

This project builds a **self-improving system** that:

1. Generates an initial prompt
2. Tests it on multiple test cases
3. Evaluates performance
4. Analyzes failures using an LLM
5. Improves the prompt
6. Repeats for multiple iterations

👉 Finally returns the **best performing prompt + performance history**

---

## 🧠 How It Works

```text
Task → Initial Prompt → Evaluate → Analyze Failures → Improve Prompt → Repeat
```

---

## 📂 Project Structure

```
prompt_optimizer/
│── main.py            # Entry point
│── optimizer.py       # Core optimization loop
│── evaluator.py       # Prompt evaluation logic
│── llm.py             # LLM API wrapper
│── utils.py           # Helper functions (optional)
│── requirements.txt   # Dependencies
```

---

## ⚙️ Installation

```bash
git clone https://github.com/summykumari567/prompt-optimizer.git
cd prompt-optimizer
pip install -r requirements.txt
```

---

## 🔑 Setup API Key

```bash
export OPENAI_API_KEY=your_api_key_here
```

(Windows)

```bash
set OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 📥 Input Format

```python
task_description: str
test_cases: list[
    {
        "input": str,
        "expected_output": str
    }
]
n_iterations: int
```

---

## 📤 Output Format

```python
{
  "optimal_prompt": str,
  "iteration_scores": list[float],
  "improvement_analysis": str
}
```

---

## 📊 Example

### Input

* Task: Sentiment Classification
* Test Cases: 4
* Iterations: 5

### Output

```
Optimal Prompt: Refined classification prompt
Scores: [0.6, 0.7, 0.8, 0.85]
Analysis: Prompt improved using feedback loop
```

---

## 💡 Real Use Case

* Automate **prompt engineering**
* Improve **chatbot accuracy**
* Optimize **LLM workflows**
* Reduce manual prompt tuning effort

---

## 🔥 Features

* ✅ Iterative prompt optimization
* ✅ Automatic failure analysis
* ✅ Early stopping (plateau detection)
* ✅ Performance tracking
* ✅ Plug-and-play with any LLM

---

## 🚀 Future Improvements

* Add LangGraph / CrewAI integration
* Add UI dashboard for performance tracking
* Add dataset logging & visualization
* Integrate RAG for domain-specific tuning

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

## 📜 License

MIT License

---

## 👩‍💻 Author

**Summy Kumari**
GitHub: https://github.com/summykumari567
