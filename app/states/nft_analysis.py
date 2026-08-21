from aiogram.fsm.state import State, StatesGroup


class NFTAnalysis(StatesGroup):
    choosing_model = State()
    choosing_background = State()