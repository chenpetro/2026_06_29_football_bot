from aiogram.filters import Command, CommandStart
from aiogram.types import BotCommand


START = "start"
UPCOMING_MATCHES = "Upcoming Matches"
STANDINGS = "Standings"
NEWS = "Football News"
FAVORITE_TEAMS = "Favorite Teams"
FOOTBALLERS = "Footballers"

COMMAND_START = CommandStart()
BOT_COMMANDS_START = (BotCommand(command="start", description="Start the bot"))


UPCOMING_MATCHES = Command("upcoming_matches")
BOT_UPCOMING_MATCHES = BotCommand(command="upcoming_matches", description="Show upcoming matches")


STANDINGS = Command("standings")
BOT_STANDINGS = BotCommand(command="standings", description="Show league standings")


NEWS = Command("news")
BOT_NEWS = BotCommand(command="news", description="Show football news")

FAVORITE_TEAMS = Command("favorite_teams")
BOT_FAVORITE_TEAMS = BotCommand(command="favorite_teams", description="Show favorite teams")

FOOTBALLERS = Command("footballers")
BOT_FOOTBALLERS = BotCommand(command="footballers", description="List of footballers")

bot_commands = (BOT_COMMANDS_START,BOT_UPCOMING_MATCHES, BOT_STANDINGS, BOT_NEWS, BOT_FAVORITE_TEAMS, BOT_FOOTBALLERS)