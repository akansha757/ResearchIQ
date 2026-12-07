
from services.ai_service import generate_ai_response

try:
    result = generate_ai_response("Say hello to ResearchIQ in one sentence.")
    print("\nGroq AI Response:")
    print(result)

except Exception as error:
    print("\nError:", error)
