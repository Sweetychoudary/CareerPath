
from ai_service import generate_response

print("Testing CareerPath AI...")

result = generate_response(
    "Introduce yourself as CareerPath AI in two sentences."
)

print("\nAI Response:")
print(result)
