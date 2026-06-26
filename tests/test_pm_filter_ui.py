import sys
import types
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# Provide lightweight stubs for optional runtime dependencies before importing the plugin.
pyrogram = types.ModuleType("pyrogram")
pyrogram_types = types.ModuleType("pyrogram.types")
pyrogram_errors = types.ModuleType("pyrogram.errors")
pyrogram_errors_exceptions = types.ModuleType("pyrogram.errors.exceptions")
pyrogram_bad_request = types.ModuleType("pyrogram.errors.exceptions.bad_request_400")


class DummyInlineKeyboardButton:
    def __init__(self, text, callback_data=None, url=None):
        self.text = text
        self.callback_data = callback_data
        self.url = url


class DummyInlineKeyboardMarkup:
    def __init__(self, inline_keyboard):
        self.inline_keyboard = inline_keyboard


class DummyMessageNotModified(Exception):
    pass


class DummyClient:
    @staticmethod
    def on_message(*args, **kwargs):
        def decorator(func):
            return func
        return decorator

    @staticmethod
    def on_callback_query(*args, **kwargs):
        def decorator(func):
            return func
        return decorator


class DummyFilters:
    def __getattr__(self, name):
        return self

    def __or__(self, other):
        return self

    def __and__(self, other):
        return self

    def __call__(self, *args, **kwargs):
        return self

    def regex(self, *args, **kwargs):
        return self


class DummyEnums:
    class ChatType:
        PRIVATE = "private"

    class ParseMode:
        MARKDOWN = "markdown"


pyrogram_types.InlineKeyboardButton = DummyInlineKeyboardButton
pyrogram_types.InlineKeyboardMarkup = DummyInlineKeyboardMarkup
pyrogram_types.CallbackQuery = object
pyrogram.Client = DummyClient
pyrogram.filters = DummyFilters()
pyrogram.enums = DummyEnums
pyrogram_errors.FloodWait = Exception
pyrogram_errors.UserIsBlocked = Exception
pyrogram_errors.MessageNotModified = DummyMessageNotModified
pyrogram_errors.PeerIdInvalid = Exception
pyrogram_errors_exceptions.bad_request_400 = pyrogram_bad_request
pyrogram_bad_request.MediaEmpty = Exception
pyrogram_bad_request.PhotoInvalidDimensions = Exception
pyrogram_bad_request.WebpageMediaEmpty = Exception

sys.modules["pyrogram"] = pyrogram
sys.modules["pyrogram.types"] = pyrogram_types
sys.modules["pyrogram.errors"] = pyrogram_errors
sys.modules["pyrogram.errors.exceptions"] = pyrogram_errors_exceptions
sys.modules["pyrogram.errors.exceptions.bad_request_400"] = pyrogram_bad_request

script_mod = types.ModuleType("Script")
script_mod.script = SimpleNamespace(OLD_MES="old", RESULT_TXT="{mention} {query}", HELP_TXT="help")
sys.modules["Script"] = script_mod

connections_mod = types.ModuleType("database.connections_mdb")
connections_mod.active_connection = lambda *args, **kwargs: None
connections_mod.all_connections = lambda *args, **kwargs: []
connections_mod.delete_connection = lambda *args, **kwargs: None
connections_mod.if_active = lambda *args, **kwargs: False
connections_mod.make_active = lambda *args, **kwargs: None
connections_mod.make_inactive = lambda *args, **kwargs: None
sys.modules["database.connections_mdb"] = connections_mod

users_chats_db_mod = types.ModuleType("database.users_chats_db")
users_chats_db_mod.db = SimpleNamespace()
sys.modules["database.users_chats_db"] = users_chats_db_mod

ia_filterdb_mod = types.ModuleType("database.ia_filterdb")
ia_filterdb_mod.Media = object
ia_filterdb_mod.get_file_details = lambda *args, **kwargs: []
ia_filterdb_mod.get_search_results = lambda *args, **kwargs: ([], 0, 0, 0)
sys.modules["database.ia_filterdb"] = ia_filterdb_mod

filters_mdb_mod = types.ModuleType("database.filters_mdb")
filters_mdb_mod.del_all = lambda *args, **kwargs: None
filters_mdb_mod.find_filter = lambda *args, **kwargs: (None, None, None, None)
filters_mdb_mod.get_filters = lambda *args, **kwargs: []
sys.modules["database.filters_mdb"] = filters_mdb_mod

stream_server_mod = types.ModuleType("plugins.stream_server")
stream_server_mod.encode_file_id = lambda file_id: file_id
stream_server_mod.build_stream_url_from_env = lambda file_id: "https://example.com/stream"
stream_server_mod.build_player_urls = lambda file_id, request=None: {
    "mx": "https://example.com/play/mx/test",
    "vlc": "https://example.com/play/vlc/test",
    "browser": "https://example.com/play/browser/test",
}
sys.modules["plugins.stream_server"] = stream_server_mod

utils_mod = types.ModuleType("utils")
utils_mod.get_size = lambda size: f"{size}B"
utils_mod.is_subscribed = lambda *args, **kwargs: True
utils_mod.get_poster = lambda *args, **kwargs: None
utils_mod.search_gagala = lambda *args, **kwargs: None
utils_mod.temp = SimpleNamespace(PM_SEARCH=True, U_NAME="bot", B_NAME="Bot")
utils_mod.get_settings = lambda *args, **kwargs: {"button": False, "file_secure": False, "imdb": False, "template": "{}", "botpm": False, "spell_check": False, "welcome": False}
utils_mod.save_group_settings = lambda *args, **kwargs: None
utils_mod.create_invite_links = lambda *args, **kwargs: {}
sys.modules["utils"] = utils_mod

info_mod = types.ModuleType("info")
info_mod.ADMINS = []
info_mod.AUTH_USERS = []
info_mod.CUSTOM_FILE_CAPTION = None
info_mod.AUTH_GROUPS = []
info_mod.P_TTI_SHOW_OFF = False
info_mod.IMDB = False
info_mod.SINGLE_BUTTON = False
info_mod.SPELL_CHECK_REPLY = False
info_mod.IMDB_TEMPLATE = "{}"
info_mod.DATABASE_URI = ""
info_mod.DATABASE_URI2 = ""
info_mod.DATABASE_URI3 = ""
info_mod.DATABASE_URI4 = ""
info_mod.DATABASE_URI5 = ""
info_mod.POSTGRES_STORAGE_LIMIT_BYTES = 0
info_mod.DELETE_USER_SEARCH_MESSAGE = False
info_mod.PM_SEARCH_GROUP_LINK = "https://t.me/test"
info_mod.PM_SEARCH_REDIRECT_TEXT = "Join {group_link}"
info_mod.HYPER_MODE = False
sys.modules["info"] = info_mod

from plugins.pm_filter import (
    _apply_selected_filters,
    _build_search_results_keyboard,
    _build_stream_buttons,
    _extract_search_categories,
    _filter_files_for_category,
)


class DummyFile(SimpleNamespace):
    pass


def test_apply_selected_filters_uses_all_selected_state():
    files = [
        DummyFile(file_name="Kalki 2898 AD Malayalam 1080P Web-DL", file_id="f1", file_size=100),
        DummyFile(file_name="Kalki 2898 AD Hindi 1080P Web-DL", file_id="f2", file_size=100),
        DummyFile(file_name="Kalki 2898 AD Tamil 720P Web-DL", file_id="f3", file_size=100),
    ]

    filtered = _apply_selected_filters(files, {"language": "Malayalam", "quality": "1080P"})

    assert len(filtered) == 1
    assert filtered[0].file_id == "f1"


def test_build_search_results_keyboard_includes_filters_and_file_buttons():
    files = [
        DummyFile(file_name="Kalki 2898 AD Malayalam 1080P", file_id="f1", file_size=100),
        DummyFile(file_name="Kalki 2898 AD Hindi 1080P", file_id="f2", file_size=100),
    ]

    keyboard = _build_search_results_keyboard(
        req=123,
        key="search-key",
        files=files,
        selected_filters={"language": "Malayalam", "quality": "1080P"},
        current_page=1,
        total_pages=1,
        offset=0,
    )

    button_texts = [button.text for row in keyboard.inline_keyboard for button in row]

    assert "🌐 Malayalam" in button_texts
    assert "💿 1080P" in button_texts
    assert "📁 Kalki 2898 AD Malayalam 1080P" in button_texts
    assert "📁 Kalki 2898 AD Hindi 1080P" in button_texts


def test_extract_search_categories_detects_season_and_episode_prefixes():
    files = [
        DummyFile(file_name="Series.S01.EP01.1080p.Hindi", file_id="f1", file_size=100),
        DummyFile(file_name="Series S02 E01 Tamil 720p", file_id="f2", file_size=100),
        DummyFile(file_name="Show.E01.2160p", file_id="f3", file_size=100),
    ]

    categories = _extract_search_categories(files)

    assert categories["season"] == ["S01", "S02"]
    assert categories["episode"] == ["E01"]


def test_filter_files_for_category_supports_season_and_episode_prefixes():
    files = [
        DummyFile(file_name="Series.S01.EP01.1080p.Hindi", file_id="f1", file_size=100),
        DummyFile(file_name="Series S02 E02 Tamil 720p", file_id="f2", file_size=100),
    ]

    season_matches = _filter_files_for_category(files, "season", "S02")
    episode_matches = _filter_files_for_category(files, "episode", "E02")

    assert [file.file_id for file in season_matches] == ["f2"]
    assert [file.file_id for file in episode_matches] == ["f2"]


def test_build_stream_buttons_include_browser_player_option():
    buttons = _build_stream_buttons("f1")

    assert len(buttons) == 3
    assert buttons[0].text == "🎬 MX Player"
    assert buttons[1].text == "🎥 VLC Player"
    assert buttons[2].text == "🌐 Browser"
