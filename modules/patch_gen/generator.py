from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

model_name = "Salesforce/codet5-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def generate_patches(code: str, issues: dict) -> list:
    issue_summary = ", ".join(f"{k}: {v}" for k, v in issues.items())
    prompt = (
        f"The following Python code has issues: {issue_summary}.\n"
        f"Please generate a corrected version of this code:\n{code}"
    )
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)
    with torch.no_grad():
        outputs = model.generate(**inputs, max_new_tokens=256)
    patch = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return [{
        "patched_code": patch,
        "patched_code_origin": "codet5-base"
    }]
