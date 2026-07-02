# session.py

players = {}


def get_player(player_id="default"):

    if player_id not in players:

        players[player_id] = {

            "objective": 1,

            "flags": [],

            "knowledge": [],

            "attempts": 0,

            "history": []

        }

    return players[player_id]


def add_attempt(player_id="default"):

    player = get_player(player_id)

    player["attempts"] += 1


def add_knowledge(player_id, item):

    player = get_player(player_id)

    if item not in player["knowledge"]:
        player["knowledge"].append(item)


def complete_objective(player_id, flag):

    player = get_player(player_id)

    if flag not in player["flags"]:
        player["flags"].append(flag)

        player["objective"] += 1
