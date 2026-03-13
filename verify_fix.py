
import json
from kiro_gateway.config import get_internal_model_id, MODEL_MAPPING

def test_mappings():
    print("Testing Model Mappings:")
    test_models = [
        "claude-sonnet-4-5",
        "claude-sonnet-4",
        "claude-haiku-4-5",
        "auto",
        "deepseek-3-2"
    ]
    
    for model in test_models:
        internal_id = get_internal_model_id(model)
        print(f"  {model} -> {internal_id}")
        
    assert get_internal_model_id("claude-sonnet-4-5") == "claude-sonnet-4.5"
    assert get_internal_model_id("claude-sonnet-4") == "claude-sonnet-4"
    assert get_internal_model_id("auto") == "claude-sonnet-4.5"
    print("\n✅ Mappings are correct!")

if __name__ == "__main__":
    test_mappings()
