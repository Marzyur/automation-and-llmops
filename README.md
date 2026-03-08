# AI Automation Lab

A small Python project that:
- asks Groq LLM questions from a dataset,
- evaluates each generated answer with another Groq call,
- traces executions with Langfuse,
- reports token savings using TOON vs JSON.

## Project Structure

- `main.py`: run loop, Langfuse tracing, TOON token report
- `automation/browser_agent.py`: question-answering client
- `evaluator/llm_evaluator.py`: answer evaluation client
- `dataset/questions.json`: input questions

## Prerequisites

- Python 3.10+
- Groq API key
- Langfuse keys (for tracing)

## Setup

Create a `.env` file in this folder (`ai-automation-lab/.env`) with:

```env
GROQ_API_KEY=your_groq_key
LANGFUSE_SECRET_KEY=your_langfuse_secret
LANGFUSE_PUBLIC_KEY=your_langfuse_public
LANGFUSE_HOST=https://cloud.langfuse.com
```

Install dependencies with `uv`:

```powershell
uv pip install groq python-dotenv langfuse toon_format tiktoken
```

## Run

```powershell
python main.py
```

Expected behavior:
- prints a TOON token optimization report,
- processes all questions from `dataset/questions.json`,
- prints answer and evaluation output,
- sends traces to Langfuse.

## Notes

- `questions.json` may include a UTF-8 BOM; `main.py` handles this via `encoding="utf-8-sig"`.
- Keep `.env` private and never commit it.
