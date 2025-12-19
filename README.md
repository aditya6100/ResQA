<div align="center">

# ResQAI: AI Disaster Response Agent 🚨

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python 3.x](https://img.shields.io/badge/Python-3.x-blue.svg)
![Built with Gemini](https://img.shields.io/badge/Built%20with-Gemini-blueviolet)

</div>

> A command-line prototype of an AI agent that monitors, analyzes, and generates response plans for disaster-related distress signals.

---

### Table of Contents

- [About The Project](#about-the-project)
- [Key Features](#key-features)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

---

## About The Project

This project is a prototype implementation of **ResQAI**, an AI agent designed to process distress signals from text messages. Its primary goal is to assist emergency responders by prioritizing incidents, identifying locations, and generating actionable response plans, all presented in a clean, structured JSON format suitable for dashboards and APIs.

This script is a simplified, self-contained version of the agent's logic, ready to be integrated into a larger system or used as a standalone tool.

## Key Features

- [x] **Distress Detection**: Identifies disaster type (e.g., Flood, Fire, Medical).
- [x] **Urgency Classification**: Classifies incident severity as HIGH, MEDIUM, or LOW.
- [x] **Entity Extraction**: Extracts key information like the number of people affected.
- [x] **Geo-Location Processing**: Infers locations and provides simulated coordinates.
- [x] **Resource Recommendation**: Suggests nearby emergency resources from a mock database.
- [x] **Action Plan Generation**: Creates a clear, step-by-step response plan.
- [x] **Structured JSON Output**: Presents all insights in a machine-readable format.

---

## Getting Started

Follow these steps to get a local copy up and running.

### Prerequisites

- Python 3.x

### Installation

1. Clone the repo:
   ```sh
   git clone https://github.com/aditya6100/ResQA.git
   ```
2. Navigate to the project directory:
   ```sh
   cd ResQA
   ```

---

## Usage

The script is designed to be run from the command line, taking the distress message as a single string argument.

**Command:**
```sh
python resqai_agent.py "Your distress message here"
```

**Example:**
```sh
python resqai_agent.py "Flood water rising near Kolhapur bridge, 3 people stuck in house"
```

<details>
<summary>Click to see Example JSON Output</summary>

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
</details>

---

## Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## License

Distributed under the MIT License. See `LICENSE` for more information.

---

## Acknowledgments

* This project was created and bootstrapped by Google's Gemini.
* Shields.io for the awesome badges.
