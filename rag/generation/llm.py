class DummyLLM:
    def generate(self, prompt):
        return "This is a placeholder LLM response.\nPrompt:\n" + prompt
