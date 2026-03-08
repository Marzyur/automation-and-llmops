import json
from langfuse import Langfuse
from automation.browser_agent import BrowserAgent
from evaluator.llm_evaluator import LLMEvaluator
from toon_format import encode, estimate_savings


langfuse=Langfuse()
browsers=BrowserAgent()
evaluators=LLMEvaluator()


with open("dataset/questions.json", encoding="utf-8-sig") as f:
    dataset=json.load(f)

# Optimize token usage with TOON encoding
TOON_dataset = encode(dataset)
savings = estimate_savings(dataset)
print("=" * 60)
print("TOON Token Optimization Report")
print("=" * 60)
print(f"JSON tokens: {savings['json_tokens']}")
print(f"TOON tokens: {savings['toon_tokens']}")
print(f"Token savings: {savings['savings']} ({savings['savings_percent']:.2f}%)")
print("=" * 60)
print()

for item in dataset:
    question=item["question"]
    
    with langfuse.start_as_current_observation(name="ai-question-answering") as trace:
        print(f"Processing: {question}")
        
        # LLM Answer Generation
        with langfuse.start_as_current_observation(
            name="groq-answer-generation",
            as_type="generation",
            model="llama-3.3-70b-versatile",
            input=question,
        ) as answer_gen:
            answer=browsers.ask_llm(question)
            answer_gen.update(output=answer)
            print(f"Answer: {answer[:100]}...")
        
        # LLM Evaluation
        with langfuse.start_as_current_observation(
            name="groq-evaluation",
            as_type="generation",
            model="llama-3.3-70b-versatile",
            input={"question": question, "answer": answer},
        ) as eval_gen:
            score=evaluators.evaluate_response(question,answer)
            eval_gen.update(output=score)
            print(f"Score: {score}\n")

langfuse.flush()