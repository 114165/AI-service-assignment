import google.generativeai as genai
from config import API_KEY, MODEL_NAME, PROVIDER


class AIGateway:

    def __init__(self):

        # Gateway Metadata (Portkey-style)
        self.metadata = {
            "user": "laiba",
            "provider": PROVIDER,
            "model": MODEL_NAME
        }

        print("Gateway Metadata:", self.metadata)


        # Provider Setup
        if PROVIDER == "gemini":

            genai.configure(
                api_key=API_KEY
            )

            self.model = genai.GenerativeModel(
                MODEL_NAME
            )

        else:
            raise ValueError(
                f"Unsupported provider: {PROVIDER}"
            )


    def generate(self, prompt):

        prompt_lower = prompt.lower()


        # Detailed Answer Mode
        if (
            "detail" in prompt_lower
            or "detailed" in prompt_lower
            or "in detail" in prompt_lower
            or "explain deeply" in prompt_lower
            or "elaborate" in prompt_lower
        ):

            enhanced_prompt = f"""
            You are a helpful AI assistant.

            Explain the topic in detail.

            Rules:
            - Use clear headings.
            - Give examples where needed.
            - Explain step by step.
            - Use simple English.
            - Make the answer easy for students to understand.

            Question:
            {prompt}
            """


        # Short Answer Mode
        else:

            enhanced_prompt = f"""
            You are a helpful AI assistant.

            Rules:
            - Answer in simple English.
            - Keep the answer short and clear.
            - Maximum 5 lines.
            - Avoid unnecessary details.
            - If technical, explain in easy words.

            Question:
            {prompt}
            """


        response = self.model.generate_content(
            enhanced_prompt
        )


        return response.text