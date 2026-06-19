from google.adk.agents import Agent

# -----------------------------
# SIMPLE OFFLINE RESPONSE ENGINE
# -----------------------------

def simple_chat(message: str) -> str:
    msg = message.lower()

    if "hello" in msg or "hi" in msg:
        return "Hello! I am your offline shopping assistant."

    if "discount" in msg or "coupon" in msg:
        return "Available codes: WELCOME50 (50%), SUMMER20 (20%)"

    if "price" in msg:
        return "Prices depend on product selection."

    if "help" in msg:
        return "I can help with discounts and basic shopping queries."

    return "Offline mode active — AI service disabled due to quota limit."

# -----------------------------
# DISCOUNT TOOL (WORKS LOCALLY)
# -----------------------------

discount_codes = {
    "WELCOME50": {"discount": 50, "used": False},
    "SUMMER20": {"discount": 20, "used": False},
}

def redeem_discount_code(user_id: str, code: str) -> str:
    if not user_id:
        return "User ID required."

    code = code.upper()

    if code not in discount_codes:
        return "Invalid code."

    if discount_codes[code]["used"]:
        return "Code already used."

    discount_codes[code]["used"] = True

    return f"{code} applied successfully! You got {discount_codes[code]['discount']}% discount."

# -----------------------------
# ROOT AGENT (NO GEMINI, NO AI)
# -----------------------------

root_agent = Agent(
    name="shopping_assistant",
    instruction="Offline shopping assistant system.",
    tools=[redeem_discount_code],
)