
import re


def extract_customer_intent(message):
    text = message.lower()

    # Identify what the customer wants
    if any(word in text for word in ["repair", "fix", "damaged", "damage"]):
        intent = "vehicle_repair"
    elif any(word in text for word in ["service", "maintenance", "oil change"]):
        intent = "vehicle_service"
    elif any(word in text for word in ["appointment", "booking", "schedule"]):
        intent = "appointment_booking"
    elif any(word in text for word in ["insurance", "claim"]):
        intent = "insurance_claim"
    else:
        intent = "general_inquiry"

    # Identify reported damage
    damage_types = []

    damage_keywords = {
        "dent": ["dent", "dented"],
        "scratch": ["scratch", "scratched"],
        "glass_damage": ["broken glass", "shattered glass", "cracked windshield"],
        "dislocation": ["dislocated", "misaligned", "loose bumper"]
    }

    for damage, keywords in damage_keywords.items():
        if any(word in text for word in keywords):
            damage_types.append(damage)

    # Identify urgency
    urgent_words = ["urgent", "immediately", "emergency", "asap", "serious"]

    if any(word in text for word in urgent_words):
        urgency = "high"
        priority = "high"
    elif any(word in text for word in ["soon", "quickly", "today"]):
        urgency = "medium"
        priority = "medium"
    else:
        urgency = "normal"
        priority = "normal"

    return {
        "customer_message": message,
        "customer_intent": intent,
        "reported_damage": damage_types,
        "urgency": urgency,
        "service_priority": priority
    }


if __name__ == "__main__":
    message = input("Enter customer message: ")

    result = extract_customer_intent(message)

    print("\nCustomer Intent Extraction Result:")
    for key, value in result.items():
        print(f"{key}: {value}")
