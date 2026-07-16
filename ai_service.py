import google.generativeai as genai

from config import API_KEY
from tools import ToolContext, tool_factory
from schemas import AIResponse, FlowDecision
from gateway import AIGateway


# Gemini setup
genai.configure(api_key=API_KEY)

# Gateway
gateway = AIGateway()


# Tool Context + Factory
context = ToolContext()

tools = tool_factory(context)

get_salary = tools["get_salary"]
get_department = tools["get_department"]


# Flow Gate Function
def should_continue(prompt):

    blocked_words = [
        "drop",
        "delete",
        "hack",
        "shutdown"
    ]

    prompt_lower = prompt.lower()

    for word in blocked_words:

        if word in prompt_lower:

            return FlowDecision(
                should_continue=False,
                reason=f"Blocked word detected: {word}"
            )

    return FlowDecision(
        should_continue=True,
        reason="Safe request"
    )


# Main AI Function
def ask_ai(prompt):

    # Forced Error Path
    if prompt.lower() == "force_error":

        return AIResponse(
            answer="Forced error path triggered",
            tool_used="error_handler",
            success=False
        )

    # Flow Gate
    decision = should_continue(prompt)

    if not decision.should_continue:

        return AIResponse(
            answer=decision.reason,
            tool_used="flow_gate",
            success=False
        )

    prompt_lower = prompt.lower()

    # Salary Tool
    if "salary" in prompt_lower:

        if "ali" in prompt_lower:

            result = get_salary("Ali")

            return AIResponse(
                answer=f"Ali's salary is {result}",
                tool_used="get_salary",
                success=True
            )

        elif "sara" in prompt_lower:

            result = get_salary("Sara")

            return AIResponse(
                answer=f"Sara's salary is {result}",
                tool_used="get_salary",
                success=True
            )

        elif "ahmed" in prompt_lower:

            result = get_salary("Ahmed")

            return AIResponse(
                answer=f"Ahmed's salary is {result}",
                tool_used="get_salary",
                success=True
            )

    # Department Tool
    if "department" in prompt_lower or "work in" in prompt_lower:

        if "ali" in prompt_lower:

            result = get_department("Ali")

            return AIResponse(
                answer=f"Ali works in {result} department",
                tool_used="get_department",
                success=True
            )

        elif "sara" in prompt_lower:

            result = get_department("Sara")

            return AIResponse(
                answer=f"Sara works in {result} department",
                tool_used="get_department",
                success=True
            )

        elif "ahmed" in prompt_lower:

            result = get_department("Ahmed")

            return AIResponse(
                answer=f"Ahmed works in {result} department",
                tool_used="get_department",
                success=True
            )

    # Normal AI Response
    response = gateway.generate(prompt)

    return AIResponse(
        answer=response,
        tool_used="none",
        success=True
    )