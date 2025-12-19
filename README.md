# ResQAI: AI Disaster Response Agent

This project is a prototype implementation of **ResQAI**, an AI agent designed to monitor, analyze, and respond to disaster-related distress signals from text messages. Its primary goal is to assist emergency responders by prioritizing incidents, identifying locations, and generating actionable response plans.

This script is a simplified, self-contained version of the agent's logic, ready to be integrated into a larger system or used as a standalone tool.

## Core Responsibilities

1.  **Distress Detection**: Determines if a message is a genuine emergency and identifies the disaster type (e.g., Flood, Fire, Medical).
2.  **Urgency Classification**: Classifies the incident's severity as HIGH, MEDIUM, or LOW.
3.  **Entity Extraction**: Extracts key information like the number of people affected and risk factors.
4.  **Geo-Location Processing**: Infers the location from the text and provides simulated coordinates.
5.  **Resource Recommendation**: Suggests nearby emergency resources based on a simulated database.
6.  **Action Plan Generation**: Creates a clear, step-by-step response plan.
7.  **Structured JSON Output**: Presents all insights in a clean, structured JSON format suitable for dashboards and APIs.

## How to Run

This script is designed to be run from the command line, taking the distress message as an argument.

### Prerequisites

-   Python 3.x

### Execution

1.  Clone the repository and navigate to the project directory.
2.  Run the script with a message in quotes:

    ```bash
    python resqai_agent.py "Your distress message here"
    ```

### Example

```bash
python resqai_agent.py "Flood water rising near Kolhapur bridge, 3 people stuck in house"
```

### Example Output

```json
{
  "incident_summary": {
    "disaster_type": "Flood",
    "urgency_level": "HIGH",
    "confidence_score": "98%"
  },
  "location": {
    "detected_location": "near kolhapur bridge",
    "latitude": "16.712",
    "longitude": "74.245",
    "accuracy": "medium"
  },
  "affected_entities": {
    "people_affected": "3",
    "risk_factors": [
      "stuck",
      "rising"
    ]
  },
  "cluster_info": {
    "cluster_id": "16.7-CL-01",
    "nearby_incidents_count": "2"
  },
  "recommended_resources": [
    {
      "type": "fire",
      "name": "KMC Fire & Rescue Brigade",
      "distance_km": "3.5"
    },
    {
      "type": "hospital",
      "name": "Chhatrapati Pramila Raje Hospital (CPR)",
      "distance_km": "4.5"
    },
    {
      "type": "police",
      "name": "Kolhapur City Police Station",
      "distance_km": "3.0"
    },
    {
      "type": "NGO",
      "name": "White Army (Disaster Response)",
      "distance_km": "5.0"
    }
  ],
  "action_plan": [
    "Step 1: Dispatch immediate water rescue team to the geo-coordinates.",
    "Step 2: Alert nearest hospital to prepare for 3 individuals with potential injuries.",
    "Step 3: Notify local police for traffic and crowd management at the incident location."
  ],
  "ui_alert_level": "red"
}
```
