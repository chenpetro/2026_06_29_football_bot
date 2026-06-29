from telegram import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def create_menu_keyboard():
    """Create main menu keyboard for football bot"""
    keyboard = [
        ["⚽ Upcoming Matches", "📊 Standings"],
        ["📰 Football News", "❤️ Favorite Teams"],
        ["👥 Footballers"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def match_details_keyboard(match_id: str):
    """Create inline keyboard for match details"""
    keyboard = [
        [InlineKeyboardButton(text="📋 Details", callback_data=f"details:{match_id}")],
        [InlineKeyboardButton(text="⭐ Add to Favorites", callback_data=f"add_favorite:{match_id}")],
        [InlineKeyboardButton(text="📤 Share", callback_data=f"share:{match_id}")]
    ]
    return InlineKeyboardMarkup(keyboard)


def pagination_keyboard(page: int, total_pages: int):
    """Create pagination keyboard"""
    keyboard = []
    if page > 1:
        keyboard.append(InlineKeyboardButton(text="⟵", callback_data=f"page:{page-1}"))
    keyboard.append(InlineKeyboardButton(text=f"{page}/{total_pages}", callback_data="noop"))
    if page < total_pages:
        keyboard.append(InlineKeyboardButton(text="⟶", callback_data=f"page:{page+1}"))
    return InlineKeyboardMarkup([keyboard])


def filters_keyboard(teams: list):
    """Create keyboard for filtering by teams"""
    keyboard = []
    for team in teams:
        keyboard.append([InlineKeyboardButton(text=team, callback_data=f"filter:team:{team}")])
    keyboard.append([InlineKeyboardButton(text="❌ Clear Filters", callback_data="filter:clear")])
    return InlineKeyboardMarkup(keyboard)


def confirm_keyboard(action: str, item_id: str):
    """Create confirmation keyboard"""
    keyboard = [
        [
            InlineKeyboardButton(text="✅ Yes", callback_data=f"confirm:{action}:{item_id}"),
            InlineKeyboardButton(text="❌ No", callback_data="cancel")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)
