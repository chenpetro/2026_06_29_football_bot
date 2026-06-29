import logging
import sys
from pathlib import Path

from aiogram import Dispatcher, html

from keyboards import create_menu_keyboard, pagination_keyboard

# Add parent directory to path to import states
sys.path.insert(0, str(Path(__file__).parent.parent))

from decor import async_log_function_call
from states import FootballerStates

# Get the directory of the current script
script_dir = Path(__file__).parent

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(filename)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(script_dir / "bot_logger.log", mode="w", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

import sys
from os import getenv
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from telegram import Message, ReplyKeyboardMarkup, Update
from commands import *
from config import TOKEN
from commands import bot_commands, START, UPCOMING_MATCHES, STANDINGS, NEWS, FAVORITE_TEAMS
import json
from decor import *

dp = Dispatcher()

# Get the directory of the current script
script_dir = Path(__file__).parent

with open(script_dir / "footballers.json", "r", encoding="utf-8") as file:
    footballers = json.load(file)

NEWS_ITEMS = [
    "Transfer window updates and match previews.",
    "Manchester City confirms contract talks with key midfielder.",
    "Arsenal reports positive injury recovery for first-team defender.",
    "Barcelona unveils new tactical setup ahead of derby clash.",
    "Real Madrid announces squad rotation plan for packed schedule.",
    "Bayern Munich extends unbeaten run in domestic competition.",
    "Liverpool youngster earns first senior team call-up.",
    "Juventus secures late winner in dramatic away fixture.",
    "PSG manager praises team's defensive discipline in recent win.",
    "Inter Milan prepares for top-of-the-table showdown this weekend.",
    "AC Milan confirms return date for injured team captain.",
    "Chelsea focuses on set-piece improvements in training camp.",
    "Tottenham scouts shortlist new striker options for next season.",
    "Borussia Dortmund talent attracts interest from European clubs.",
    "Atletico Madrid posts strong home form statistics this month.",
    "Napoli continues title push with important clean-sheet victory.",
    "Ajax academy graduate signs long-term professional contract.",
    "Porto targets midfield reinforcements before transfer deadline.",
    "Benfica coach highlights pressing intensity after latest match.",
    "Roma confirms pre-match fitness tests for two starters.",
    "Sevilla announces youth prospects for upcoming cup tie."
]
NEWS_PAGE_SIZE = 10


def build_news_page(page: int) -> tuple[str, int, int]:
    total_pages = (len(NEWS_ITEMS) + NEWS_PAGE_SIZE - 1) // NEWS_PAGE_SIZE
    page = max(1, min(page, total_pages))

    start = (page - 1) * NEWS_PAGE_SIZE
    end = start + NEWS_PAGE_SIZE
    page_items = NEWS_ITEMS[start:end]

    lines = [f"{start + i + 1}. {item}" for i, item in enumerate(page_items)]
    text = "Latest football news:\n" + "\n".join(lines)
    return text, total_pages, page

for player in footballers:
    print(player["name"])

@dp.message(COMMAND_START)
@async_log_function_call
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!", 
                         reply_markup=create_menu_keyboard())

@async_log_function_call
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Football Info Bot!\nChoose an option:",
        reply_markup=create_menu_keyboard()
    )

@async_log_function_call
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        """
Available commands:
/start - Start the bot
/matches - Upcoming matches
/standings - League standings
/news - Football news
/favorite_teams - Show favorite teams
/footballers - List of footballers
"""
    )

@async_log_function_call
# /matches command
async def matches(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Upcoming matches:\n"
        "Arsenal vs Chelsea\n"
        "Barcelona vs Real Madrid\n"
        "Bayern vs Dortmund"
    )


@async_log_function_call
async def standings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Premier League Standings:\n"
        "1. Arsenal\n"
        "2. Manchester City\n"
        "3. Liverpool"
    )

@async_log_function_call
async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text, total_pages, page = build_news_page(1)
    await update.message.reply_text(
        text,
        reply_markup=pagination_keyboard(page, total_pages)
    )


@async_log_function_call
async def news_pagination_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if query is None:
        return

    await query.answer()
    data = query.data or ""

    if data == "noop":
        return

    if not data.startswith("page:"):
        return

    page_str = data.split(":", 1)[1]
    if not page_str.isdigit():
        return

    text, total_pages, page = build_news_page(int(page_str))
    await query.edit_message_text(
        text=text,
        reply_markup=pagination_keyboard(page, total_pages)
    )


@async_log_function_call
async def buton_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text in ("Upcoming Matches", "⚽ Upcoming Matches"):
        await matches(update, context)

    elif text in ("Standings", "📊 Standings"):
        await standings(update, context)

    elif text in ("Football News", "📰 Football News"):
        await news(update, context)

    elif text in ("Favorite Teams", "❤️ Favorite Teams"):
        await update.message.reply_text(
            "Your favorite teams feature will be added soon!"
        )
    
    elif text == "👥 Footballers":
        await add_footballer_handler(update, context)
    
    elif 'state' in context.user_data:
        # User is in the process of adding a footballer
        await handle_footballer_input(update, context)
@async_log_function_call
async def footballers(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = "List of Footballers:\n"
    for player in footballers:
        message += f"- {player['name']}\n"
    await update.message.reply_text(message)
@sync_log_function_call
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("matches", matches))
    app.add_handler(CommandHandler("standings", standings))
    app.add_handler(CommandHandler("news", news))
    app.add_handler(CommandHandler("favorite_teams", buton_handler))
    app.add_handler(CallbackQueryHandler(news_pagination_callback, pattern=r"^(page:\d+|noop)$"))

    app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, buton_handler)
)

    print("Bot is running...")
    app.run_polling()

@async_log_function_call
async def add_footballer_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start adding a new footballer"""
    context.user_data['state'] = 'name_state'
    await update.message.reply_text("Please enter the footballer's name:")

@async_log_function_call
async def handle_footballer_input(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle footballer input based on current state"""
    current_state = context.user_data.get('state')
    text = update.message.text
    
    if current_state == 'name_state':
        context.user_data['name'] = text
        context.user_data['state'] = 'country_state'
        await update.message.reply_text("Please enter the footballer's country:")
    
    elif current_state == 'country_state':
        context.user_data['country'] = text
        context.user_data['state'] = 'club_state'
        await update.message.reply_text("Please enter the footballer's club:")
    
    elif current_state == 'club_state':
        context.user_data['club'] = text
        context.user_data['state'] = 'position_state'
        await update.message.reply_text("Please enter the footballer's position:")
    
    elif current_state == 'position_state':
        context.user_data['position'] = text
        context.user_data['state'] = 'number_state'
        await update.message.reply_text("Please enter the footballer's number:")
    
    elif current_state == 'number_state':
        context.user_data['number'] = text
        # All data collected, save it
        await update.message.reply_text("Footballer successfully added!")
        # Clear state data
        context.user_data.pop('state', None)
        for key in ['name', 'country', 'club', 'position', 'number']:
            context.user_data.pop(key, None)



if __name__ == "__main__":
    main()
    