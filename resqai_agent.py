import json
import re
import sys

# --- FAKE DATABASE & CONFIGURATION ---

# Simulated keywords to detect disaster type and urgency
DISASTER_KEYWORDS = {
    "Flood": ["flood", "water", "drowning", "rising"],
    "Fire": ["fire", "smoke", "burning"],
    "Medical": ["unconscious", "ambulance", "injury", "medical", "heart attack"],
    "Accident": ["accident", "crash"],
}

URGENCY_KEYWORDS = {
    "HIGH": ["stuck", "trapped", "unconscious", "drowning", "spreading"],
    "MEDIUM": ["injury", "damage", "assistance needed"],
}

# Simulated location database (Latitude, Longitude)
LOCATION_DATABASE = {
    "kolhapur bridge": {"lat": 16.712, "lon": 74.245, "accuracy": "medium"},
    "midc area": {"lat": 19.076, "lon": 72.877, "accuracy": "low"}, # Example for Mumbai
}

# Simulated emergency resources database
RESOURCE_DATABASE = {
    "kolhapur": [
        {"type": "fire", "name": "KMC Fire & Rescue Brigade", "distance_km": "3.5"},
        {"type": "hospital", "name": "Chhatrapati Pramila Raje Hospital (CPR)", "distance_km": "4.5"},
        {"type": "police", "name": "Kolhapur City Police Station", "distance_km": "3.0"},
        {"type": "NGO", "name": "White Army (Disaster Response)", "distance_km": "5.0"},
    ]
}

# --- CORE LOGIC FUNCTIONS ---

def detect_disaster(text):
    """Detects disaster type based on keywords."""
    text_lower = text.lower()
    for disaster_type, keywords in DISASTER_KEYWORDS.items():
        if any(keyword in text_lower for keyword in keywords):
            return disaster_type, "98%"
    return "other", "70%"

def classify_urgency(text):
    """Classifies urgency level based on keywords."""
    text_lower = text.lower()
    if any(keyword in text_lower for keyword in URGENCY_KEYWORDS["HIGH"]):
        return "HIGH"
    if any(keyword in text_lower for keyword in URGENCY_KEYWORDS["MEDIUM"]):
        return "MEDIUM"
    return "LOW"

def extract_entities(text):
    """Extracts number of people and risk factors."""
    people_affected = "N/A"
    # Simple regex to find numbers near the word "people" or "person"
    match = re.search(r'(\d+)\s+(people|person)', text, re.IGNORECASE)
    if match:
        people_affected = match.group(1)
    
    risk_factors = [kw for kw_group in URGENCY_KEYWORDS.values() for kw in kw_group if kw in text.lower()]
    return people_affected, risk_factors

def process_geolocation(text):
    """Finds location from text and simulates lat/lon lookup."""
    text_lower = text.lower()
    for loc_keyword, data in LOCATION_DATABASE.items():
        if loc_keyword in text_lower:
            return {
                "detected_location": f"near {loc_keyword}",
                "latitude": str(data["lat"]),
                "longitude": str(data["lon"]),
                "accuracy": data["accuracy"],
            }
    return {
        "detected_location": "Unknown",
        "latitude": "N/A",
        "longitude": "N/A",
        "accuracy": "low",
    }

def recommend_resources(location_info):
    """Recommends nearest resources based on detected location."""
    detected_loc = location_info.get("detected_location", "").lower()
    if "kolhapur" in detected_loc:
        return RESOURCE_DATABASE["kolhapur"]
    return []

def generate_action_plan(summary, entities):
    """Generates a simple, step-by-step action plan."""
    plan = []
    disaster = summary.get("disaster_type")
    people = entities.get("people_affected", "N/A")

    if disaster == "Flood":
        plan.append("Step 1: Dispatch immediate water rescue team to the geo-coordinates.")
    elif disaster == "Fire":
        plan.append("Step 1: Dispatch fire brigade to the geo-coordinates with high priority.")
    elif disaster == "Medical":
        plan.append("Step 1: Dispatch ambulance to the geo-coordinates immediately.")
    else:
        plan.append("Step 1: Dispatch first responder team to assess the situation at the geo-coordinates.")
        
    plan.append(f"Step 2: Alert nearest hospital to prepare for {people} individuals with potential injuries.")
    plan.append("Step 3: Notify local police for traffic and crowd management at the incident location.")
    
    return plan

def analyze_distress_message(message):
    """
    Main analysis pipeline for processing an incoming distress message.
    """
    if not message or message.isspace():
        return {
            "incident_summary": {"disaster_type": "none detected", "urgency_level": "LOW", "confidence_score": "0%"},
            "location": {"detected_location": "N/A", "latitude": "N/A", "longitude": "N/A", "accuracy": "low"},
            "affected_entities": {"people_affected": "N/A", "risk_factors": []},
            "cluster_info": {"cluster_id": "N/A", "nearby_incidents_count": "0"},
            "recommended_resources": [],
            "action_plan": ["No action required, message is empty or invalid."],
            "ui_alert_level": "green"
        }

    disaster_type, confidence = detect_disaster(message)
    urgency_level = classify_urgency(message)
    people_affected, risk_factors = extract_entities(message)
    location_info = process_geolocation(message)
    resources = recommend_resources(location_info)
    
    summary = {
        "disaster_type": disaster_type,
        "urgency_level": urgency_level,
        "confidence_score": confidence,
    }
    
    entities = {
        "people_affected": people_affected,
        "risk_factors": risk_factors
    }

    action_plan = generate_action_plan(summary, entities)

    ui_alert_map = {"HIGH": "red", "MEDIUM": "orange", "LOW": "green"}

    # Assemble the final JSON output
    analysis_result = {
        "incident_summary": summary,
        "location": location_info,
        "affected_entities": entities,
        "cluster_info": { # Simulated cluster info
            "cluster_id": f"{location_info.get('latitude', 'N/A')[:4].upper()}-CL-01" if location_info.get('latitude') != "N/A" else "N/A",
            "nearby_incidents_count": str(len(resources) - 2) if resources else "0"
        },
        "recommended_resources": resources,
        "action_plan": action_plan,
        "ui_alert_level": ui_alert_map.get(urgency_level, "green")
    }
    
    return analysis_result

# --- MAIN EXECUTION ---

if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_message = sys.argv[1]
    else:
        # Default message if no input is provided
        input_message = "Flood water rising near Kolhapur bridge, 3 people stuck in house"
        print(f"No input message provided. Using default example:\n'{input_message}'\n")

    result = analyze_distress_message(input_message)
    
    # Print the formatted JSON output
    print(json.dumps(result, indent=2))
