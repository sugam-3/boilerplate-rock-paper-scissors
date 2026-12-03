def player(prev_play, opponent_history=[], my_history=[], play_order={}):
    # Reset state at the start of each match
    if not prev_play:
        opponent_history.clear()
        my_history.clear()
        play_order.clear()
        my_history.append("R")
        return "R"

    opponent_history.append(prev_play)

    # Combine your move and the opponent's move from each turn into a single state (e.g., "RP")
    joint_history = [m + o for m, o in zip(my_history, opponent_history)]

    n = 3
    prediction = "P"

    if len(joint_history) > n:
        # Record the sequence of the last (n + 1) joint turns
        last_sequence = "".join(joint_history[-(n + 1) :])
        play_order[last_sequence] = play_order.get(last_sequence, 0) + 1

        # Look at the last n joint turns to predict the opponent's next move
        current_pattern = "".join(joint_history[-n:])
        potential_plays = [
            current_pattern + m + o
            for m in ["R", "P", "S"]
            for o in ["R", "P", "S"]
        ]

        # Find the most frequent next joint turn and extract the opponent's move (last character)
        best_next = max(potential_plays, key=lambda k: play_order.get(k, 0))
        if play_order.get(best_next, 0) > 0:
            prediction = best_next[-1]

    ideal_response = {"P": "S", "R": "P", "S": "R"}
    my_move = ideal_response[prediction]
    my_history.append(my_move)
    return my_move
