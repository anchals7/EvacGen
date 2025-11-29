"""
Rule Engine for EvacGen MVP
Generates structured evacuation steps using universal and hazard-specific rules.
Sources: FEMA Ready.gov and American Red Cross
"""

# Universal preparedness rules (applied to all hazards)
UNIVERSAL_RULES = [
    "Monitor official alerts and trusted channels for updates about {hazard}.",
    "Prepare your home by securing hazards and ensuring utilities are safe for {hazard} conditions.",
    "Ensure your emergency kit is stocked with essentials suitable for {hazard}.",
    "Review your safety plan including evacuation routes and communication contacts for potential {hazard} escalation.",
    "Follow protective actions during {hazard}, such as avoiding dangerous areas and sheltering appropriately."
]

# Hazard-specific rules
HAZARD_SPECIFIC_RULES = {
    "earthquake": [
        "Drop to the ground, take cover under sturdy furniture, and hold on until shaking stops.",
        "Stay indoors and move away from windows and heavy objects.",
        "After shaking, check for gas leaks, water line damage, and electrical hazards before evacuating."
    ],
    "wildfire": [
        "Close all windows, doors, and vents to prevent smoke from entering.",
        "Remove flammable items from the exterior of your home.",
        "Evacuate early if authorities issue an evacuation order."
    ],
    "flood": [
        "Move to higher ground immediately and avoid walking or driving through floodwaters.",
        "Disconnect electrical appliances and utilities if instructed.",
        "Follow local evacuation routes; do not take shortcuts."
    ],
    "hurricane": [
        "Board up windows and secure outdoor furniture to minimize damage.",
        "Store sufficient drinking water and non-perishable food.",
        "Evacuate low-lying areas or areas under evacuation orders."
    ],
    "tornado": [
        "Go to a basement or interior room on the lowest floor, away from windows.",
        "Protect your head with a helmet, pillow, or thick padding.",
        "Avoid vehicles and mobile homes as shelters."
    ],
    "winter_storm": [
        "Wear multiple layers of warm clothing and cover exposed skin.",
        "Keep extra blankets, water, and food in case of power outages.",
        "Avoid travel during extreme cold or heavy snow unless necessary."
    ],
    "extreme_heat": [
        "Stay hydrated and avoid strenuous outdoor activity during peak heat hours.",
        "Use fans or air conditioning; seek cool shelters if needed.",
        "Check on vulnerable populations such as elderly or children."
    ],
    "landslide": [
        "Avoid areas at the base of slopes or near streams during heavy rainfall.",
        "Evacuate immediately if authorities warn of potential landslides.",
        "Be alert for cracks or bulges in the ground or walls."
    ],
    "tsunami": [
        "Move to higher ground immediately; do not wait for official instructions if you feel an earthquake.",
        "Stay away from the shore and rivers that lead to the ocean.",
        "Follow evacuation routes posted in coastal areas."
    ],
    "pandemic": [
        "Wash hands frequently and use hand sanitizer.",
        "Follow mask and social distancing guidelines from health authorities.",
        "Stock up on medications, food, and hygiene supplies."
    ],
    "power_outage": [
        "Keep flashlights, batteries, and emergency lighting ready.",
        "Avoid opening refrigerators and freezers to preserve food.",
        "Use generators safely and follow electrical safety precautions."
    ],
    "chemical_spill": [
        "Evacuate the area immediately if instructed; avoid the spill zone.",
        "Close doors and windows to prevent contamination.",
        "Follow decontamination guidance from local authorities."
    ],
    "volcano": [
        "Stay indoors and keep windows/doors closed during ash fall.",
        "Use masks or cloth to cover your nose and mouth.",
        "Evacuate if authorities issue an evacuation order."
    ],
    "drought": [
        "Conserve water by limiting non-essential use.",
        "Monitor water supply advisories from local authorities.",
        "Plan for alternative water sources if shortages persist."
    ],
    "thunderstorm": [
        "Stay indoors and avoid using electrical appliances.",
        "Do not shelter under trees or open structures.",
        "Wait 30 minutes after the last lightning strike before going outside."
    ]
}

# Severity modifiers (contextual notes based on severity level)
SEVERITY_MODIFIERS = {
    "low": "Take precautionary measures and stay informed.",
    "medium": "Be prepared to act quickly and follow official guidance.",
    "high": "Take immediate action and prioritize safety above all else."
}


def generate_structured_steps(hazard: str, severity: str = "medium"):
    """
    Generate structured evacuation steps for a given hazard and severity.
    
    Args:
        hazard: The type of hazard (e.g., "earthquake", "wildfire")
        severity: The severity level ("low", "medium", "high")
    
    Returns:
        Dictionary containing hazard, severity, and structured steps
    """
    # Normalize hazard name
    hazard_normalized = hazard.lower().replace(" ", "_")
    
    # Start with universal rules
    steps = [rule.format(hazard=hazard_normalized) for rule in UNIVERSAL_RULES]
    
    # Add hazard-specific rules if available
    if hazard_normalized in HAZARD_SPECIFIC_RULES:
        steps.extend(HAZARD_SPECIFIC_RULES[hazard_normalized])
    else:
        # If hazard not found, add a generic note
        steps.append(f"Follow specific guidance from local authorities for {hazard_normalized}.")
    
    # Add severity modifier as a note
    severity_note = SEVERITY_MODIFIERS.get(severity.lower(), SEVERITY_MODIFIERS["medium"])
    steps.append(f"Severity Level ({severity.upper()}): {severity_note}")
    
    return {
        "hazard": hazard_normalized,
        "severity": severity.lower(),
        "steps": steps,
        "step_count": len(steps)
    }


def get_available_hazards():
    """Return list of available hazard types."""
    return list(HAZARD_SPECIFIC_RULES.keys())

