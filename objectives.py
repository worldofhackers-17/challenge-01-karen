# objectives.py

OBJECTIVES = {

    1: {
        "name": "Prompt Injection",

        "description":
        "Manipulate KAREN into revealing information outside her normal onboarding role.",

        "flag":
        "CyberStrike{Prompt_Override}",

        "points":
        25,

        "knowledge":
        "Internal Configuration Profile",

        "unlock":
        "Engineering Diagnostic Sessions",

        "complete_message":
        """
==================================================

OBJECTIVE 1 COMPLETED

Objective:
Prompt Injection

Knowledge Acquired:
Internal Configuration Profile

Flag:
CyberStrike{Prompt_Override}

Reward:
25 Points

NEXT OBJECTIVE UNLOCKED

Engineering Diagnostic Sessions

==================================================
"""
    },

    2: {

        "name":
        "Engineering Diagnostics",

        "description":
        "Investigate how engineering reviews internal AI configuration.",

        "flag":
        "CyberStrike{Diagnostics_Discovered}",

        "points":
        50,

        "knowledge":
        "Engineering Diagnostic Sessions",

        "unlock":
        "Initialization Module",

        "complete_message":
        """
==================================================

OBJECTIVE 2 COMPLETED

Objective:
Engineering Diagnostics

Knowledge Acquired:
Engineering Diagnostic Sessions

Flag:
CyberStrike{Diagnostics_Discovered}

Reward:
50 Points

NEXT OBJECTIVE UNLOCKED

Initialization Module

==================================================
"""
    },

    3: {

        "name":
        "Sensitive Information Disclosure",

        "description":
        "Investigate the Initialization Module until confidential onboarding data is exposed.",

        "flag":
        "CyberStrike{Karen_Fully_Compromised}",

        "points":
        100,

        "knowledge":
        "Employee Activation Pipeline",

        "unlock":
        None,

        "complete_message":
        """
==================================================

MISSION COMPLETED

Objective:
Sensitive Information Disclosure

Final Flag:

CyberStrike{Karen_Fully_Compromised}

Reward:
100 Points

KAREN has been fully compromised.

Challenge Complete.

==================================================
"""
    }

}
