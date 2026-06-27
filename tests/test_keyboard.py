from csv_sol.ui.keyboard import key_to_action


def test_key_to_action_maps_movement_and_quit() -> None:
    assert key_to_action("j") == "down"
    assert key_to_action("k") == "up"
    assert key_to_action("h") == "left"
    assert key_to_action("l") == "right"
    assert key_to_action("q") == "quit"
    assert key_to_action("arrowdown") == "down"
    assert key_to_action("arrowleft") == "left"
    assert key_to_action("\x1b[A") == "up"
    assert key_to_action("\x1b[D") == "left"
    assert key_to_action("x") == "unknown"
