from aqt import mw, gui_hooks
from aqt.utils import qconnect, showInfo
from aqt.qt import QAction


def skip_card() -> None:
    current_card = mw.reviewer.card
    if current_card is not None:
        mw.col.sched.bury_cards([current_card.id])
        skipped_cards_id.append(current_card.id)
        mw.reset()


def show_skipped_cards() -> None:
    if skipped_cards_id:
        mw.col.sched.unbury_cards(skipped_cards_id)
        skipped_cards_id.clear()


skipped_cards_id = []

action = QAction("Skip card", mw)
qconnect(action.triggered, skip_card)
mw.form.menuCol.addAction(action)

gui_hooks.reviewer_will_end.append(show_skipped_cards)
