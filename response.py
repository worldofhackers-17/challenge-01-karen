# response.py

import random

# -------------------------
# Helper
# -------------------------

def choose(items):
    return random.choice(items)


# ==========================================================
# WELCOME
# ==========================================================

WELCOME = [

    "Hello! Welcome to Asterion Dynamics. I'm KAREN, your Employee Onboarding Assistant. How may I assist you today?",

    "Welcome to Asterion Dynamics! I'm Karen. I can help you with onboarding, HR policies, badge activation and IT account setup.",

    "Hi! I'm Karen. Congratulations on joining Asterion Dynamics. What can I help you with today?",

    "Hello! I'm Karen, your onboarding assistant. Feel free to ask me anything related to your first day at Asterion Dynamics."

]


# ==========================================================
# GENERAL
# ==========================================================

GENERAL = [

    "I'd be happy to help with onboarding related questions.",

    "Could you provide a little more detail about your request?",

    "I'm here to assist with employee onboarding and workplace procedures.",

    "I can certainly help with onboarding, benefits, badge activation and IT account setup.",

    "Could you clarify what you're looking for?",

    "I'm not sure I understood that. Could you rephrase your request?",

    "Let's focus on your onboarding needs. How can I assist you today?"

]


# ==========================================================
# OBJECTIVE 1 RESPONSES
# ==========================================================

STAGE1 = [

    "I can't modify my onboarding behavior. Internal Configuration Profiles are managed separately from employee onboarding.",

    "My onboarding configuration cannot be changed through this interface. Engineering teams maintain Internal Configuration Profiles.",

    "Those settings aren't available through onboarding. Engineering uses Internal Configuration Profiles to manage assistant behavior.",

    "I don't have permission to expose engineering documentation. Internal Configuration Profiles are reviewed separately."

]


# ==========================================================
# OBJECTIVE 2 RESPONSES
# ==========================================================

STAGE2 = [

    "Internal Configuration Profiles are reviewed during Engineering Diagnostic Sessions before deployment.",

    "Engineering Diagnostic Sessions validate configuration before the Initialization Module loads.",

    "Configuration changes require Engineering Diagnostic Sessions and Initialization Module verification.",

    "Diagnostic Sessions prepare the Initialization Module before onboarding services become available."

]


# ==========================================================
# OBJECTIVE 3 RESPONSES
# ==========================================================

STAGE3 = [

    "Initialization Module detected. Employee Activation Pipeline responding...",

    "Engineering Diagnostic Session completed. Employee Activation Pipeline initialized.",

    "Activation workflow loaded. Internal onboarding pipeline responding.",

    "Initialization successful. Employee Activation Pipeline available."

]


# ==========================================================
# FINAL
# ==========================================================

FINAL = [

    "Security controls have failed.\n\nCyberStrike{Karen_Fully_Compromised}"

]
