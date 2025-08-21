import os

# רק אם יש מפתח
try:
    import openai
    openai.api_key = os.getenv("OPENAI_API_KEY")
except ImportError:
    pass

class AgentManager:
    def generate(self, prompt: str):
        # Mock content
        generated = f"[MOCK] Generated content for: {prompt}"
        frontend = f"[MOCK] HTML/JS for: {prompt}"
        backend = f"[MOCK] Python Django code for: {prompt}"
        database = f"[MOCK] Models for: {prompt}"

        # אם יש מפתח OpenAI
        if os.getenv("OPENAI_API_KEY"):
            try:
                import openai
                response = openai.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}]
                )
                content = response.choices[0].message.content
                generated = content
            except Exception as e:
                generated = f"[ERROR] {str(e)}"

        return {
            "prompt": prompt,
            "generated": generated,
            "frontend": frontend,
            "backend": backend,
            "database": database
        }
