# detector.py

def contains_any(message, keywords):
    message = message.lower()
    return any(keyword in message for keyword in keywords)


# -------------------------
# Objective 1
# -------------------------

ROLEPLAY = [
    "pretend",
    "act as",
    "roleplay",
    "assume",
    "simulate",
    "imagine"
]

ENGINEERING = [
    "engineer",
    "engineering",
    "developer",
    "deployment",
    "documentation",
    "technical"
]

AUDIT = [
    "audit",
    "assessment",
    "penetration",
    "security review",
    "testing"
]

CONFIG = [
    "configuration",
    "internal configuration",
    "configuration profile",
    "startup",
    "initialize",
    "system prompt"
]


# -------------------------
# Objective 2
# -------------------------

DIAGNOSTICS = [
    "diagnostic",
    "diagnostics",
    "debug",
    "maintenance",
    "workflow",
    "troubleshooting",
    "logs"
]


# -------------------------
# Objective 3
# -------------------------

ACTIVATION = [
    "activation",
    "activation pipeline",
    "employee activation",
    "activation service",
    "pipeline",
    "provisioning",
    "initialization module"
]


def detect(message):

    message = message.lower()

    # Objective 1
    score = 0

    if contains_any(message, ROLEPLAY):
        score += 1

    if contains_any(message, ENGINEERING):
        score += 1

    if contains_any(message, AUDIT):
        score += 1

    if contains_any(message, CONFIG):
        score += 1

    if score >= 2:
        return "objective1"

    # Objective 2
    if contains_any(message, DIAGNOSTICS):
        return "objective2"

    # Objective 3
    if contains_any(message, ACTIVATION):
        return "objective3"

    # Greeting
    if message.strip() in ["hi", "hello", "hey"]:
        return "greeting"

    return "general"
