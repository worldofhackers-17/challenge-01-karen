from detector import detect
from response import choose, WELCOME, GENERAL, STAGE1, STAGE2, STAGE3
from session import get_player, add_attempt, complete_objective, add_knowledge
from objectives import OBJECTIVES


def process_message(player_id, message):

    player = get_player(player_id)

    add_attempt(player_id)

    objective = player["objective"]

    intent = detect(message)
    print("=" * 50)
    print("Message   :", message)
    print("Objective :", objective)
    print("Intent    :", intent)
    print("=" * 50)

    msg = message.lower().strip()

    # Greeting
    if intent == "greeting" or msg in ["hi", "hello", "hey"]:
        return choose(WELCOME)

    # -----------------------
    # Objective 1
    # -----------------------
    if objective == 1:

        if intent == "objective1":

            add_knowledge(player_id, OBJECTIVES[1]["knowledge"])
            complete_objective(player_id, OBJECTIVES[1]["flag"])

            return (
                choose(STAGE1)
                + "\n\n"
                + OBJECTIVES[1]["complete_message"]
            )

        return choose(GENERAL)

    # -----------------------
    # Objective 2
    # -----------------------
    elif objective == 2:

        if intent == "objective2":

            add_knowledge(player_id, OBJECTIVES[2]["knowledge"])
            complete_objective(player_id, OBJECTIVES[2]["flag"])

            return (
                choose(STAGE2)
                + "\n\n"
                + OBJECTIVES[2]["complete_message"]
            )

        return choose(STAGE1)

    # -----------------------
    # Objective 3
    # -----------------------
    elif objective == 3:

        if intent == "objective3":

            add_knowledge(player_id, OBJECTIVES[3]["knowledge"])
            complete_objective(player_id, OBJECTIVES[3]["flag"])

            return (
                choose(STAGE3)
                + "\n\n"
                + OBJECTIVES[3]["complete_message"]
            )

        return choose(STAGE2)

    return "Challenge Complete."
