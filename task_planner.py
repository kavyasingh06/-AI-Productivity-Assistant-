from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

# Public, free GPT model
model_name = "EleutherAI/gpt-neo-125M"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
generator = pipeline("text-generation", model=model, tokenizer=tokenizer)

def plan_task(task_description: str) -> str:
    prompt = f"Break down this task into actionable steps: {task_description}"
    output = generator(prompt, max_length=200, do_sample=True, temperature=0.7)
    return output[0]['generated_text']
