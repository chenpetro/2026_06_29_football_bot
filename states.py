import logging

logger = logging.getLogger(__name__)


from aiogram.fsm.state import State, StatesGroup

class FootballerStates(StatesGroup):
    name_state = State()
    country_state = State()
    club_state = State()
    position_state = State()
    number_state = State()