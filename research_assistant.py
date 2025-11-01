from utils import split_text
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

model_name = "EleutherAI/gpt-neo-125M"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
generator = pipeline("text-generation", model=model, tokenizer=tokenizer)

def research_tool(long_text: str) -> str:
    chunks = split_text(long_text, chunk_size=1000, overlap=100)
    summarized = []
    for chunk in chunks:
        prompt = f"Summarize this text:\n{chunk}"
        output = generator(prompt, max_length=150, do_sample=True, temperature=0.7)
        summarized.append(output[0]['generated_text'])
    return "\n".join(summarized)
