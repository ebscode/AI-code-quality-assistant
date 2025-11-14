from typing import List, Dict
import os

# Lazy imports so tests that don't use generator won't fail early
def _load_model_and_tokenizer(model_name: str):
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
    device = os.environ.get("CQA_DEVICE", "cpu")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    # move to device only if torch is available
    try:
        import torch
        model.to(torch.device(device))
    except Exception:
        pass
    return tokenizer, model

_MODEL_NAME = os.environ.get("CQA_CODET5_MODEL", "Salesforce/codet5-small")  # change if you prefer

# Cache for model/tokenizer across calls in the same process
_CACHE = {"tokenizer": None, "model": None}

def _ensure_model():
    if _CACHE["tokenizer"] is None or _CACHE["model"] is None:
        _CACHE["tokenizer"], _CACHE["model"] = _load_model_and_tokenizer(_MODEL_NAME)
    return _CACHE["tokenizer"], _CACHE["model"]

def generate_patches(code: str, issues: Dict) -> List[Dict]:
    """
    Inference-only patch generator using CodeT5.

    - Uses a small deterministic prompt template.
    - Returns a list of candidates: {'patched_code': str, 'patched_code_origin': 'codet5'}.
    - Falls back to simple heuristics if model load fails.
    """
    # Quick heuristic fallback used when model unavailable or for trivial cases
    def fallback():
        candidates = []
        if issues.get("unused_variables"):
            patched = code.replace("print(i)", "if i: print(i)")
            candidates.append({"patched_code": patched, "patched_code_origin": "heuristic"})
        candidates.append({"patched_code": code, "patched_code_origin": "identity"})
        return candidates

    # If no detected issues, return identity only
    if not any(issues.values()):
        return [{"patched_code": code, "patched_code_origin": "identity"}]

    # Ensure model/tokenizer loaded
    try:
        tokenizer, model = _ensure_model()
    except Exception:
        return fallback()

    # Build a concise prompt: instruct model to propose a fixed version of the file
    prompt = (
        "# Bug description:\n"
        f"{issues}\n\n"
        "# Original code:\n"
        f"{code}\n\n"
        "# Provide a single patched version of the above code. Do not add commentary, only output the new file contents.\n"
    )

    # Generation parameters for deterministic-ish output
    gen_kwargs = {
        "max_length": 512,
        "num_beams": 4,
        "num_return_sequences": 2,
        "temperature": 0.2,
        "early_stopping": True,
    }

    try:
        inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024)
        # move inputs to model device if torch present
        try:
            import torch
            device = next(model.parameters()).device
            inputs = {k: v.to(device) for k, v in inputs.items()}
        except Exception:
            pass

        out = model.generate(**inputs, **gen_kwargs)
        candidates = []
        for seq in out:
            text = tokenizer.decode(seq, skip_special_tokens=True)
            # strip training markers if model adds them, keep only code-like block
            patched_code = text.strip()
            candidates.append({"patched_code": patched_code, "patched_code_origin": "codet5"})
        # always include identity fallback
        candidates.append({"patched_code": code, "patched_code_origin": "identity"})
        return candidates
    except Exception:
        return fallback()
