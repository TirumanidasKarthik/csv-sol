from csv_sol.services.navigation import ViewState
from csv_sol.ui.keyboard import key_to_action


def test_view_state_moves() -> None:
    state = ViewState()

    state.move_down()
    state.move_right()

    assert state.row == 1
    assert state.col == 1


def test_page_navigation_moves_the_viewport() -> None:
    state = ViewState(row=3, start_row=0)

    state.page_forward(3)

    assert state.start_row == 3


def test_ctrl_keys_map_to_page_actions() -> None:
    assert key_to_action("\x04") == "page_forward"
    assert key_to_action("\x02") == "page_backward"
