from vllm import LLM, SamplingParams

MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.2"

class LLMEngine:
    def __init__(self):
        self.llm = LLM(
            model=MODEL_NAME,
            dtype="float16",
            max_model_len=2048,              # 🔥 reduce from 32k
            gpu_memory_utilization=0.95,     # 🔥 increase
        )

    def generate(self, prompt, max_new_tokens=512, temperature=0.2):
        sampling_params = SamplingParams(
            temperature=temperature,
            max_tokens=max_new_tokens
        )

        outputs = self.llm.generate([prompt], sampling_params)
        return outputs[0].outputs[0].text