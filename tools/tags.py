"""Tags of the site: one shared vocabulary with translations, and 2-4 tags per app.

The first tag of an app is its category from nimvoro.json (CATEGORY_TAG maps the English category to a tag).
The "linux" and "macos" tags are added automatically to every app whose manifest lists that platform, so they
are not listed by hand. check.py fails when an app of the catalog has no tags, uses a tag outside TAGS, or a tag
has no en/ru/uk label. When you add an app, add a line to APP_TAGS (and a tag to TAGS if none fits).
"""

TAGS = {
    "productivity": {"en": "Productivity", "ru": "Продуктивность", "uk": "Продуктивність"},
    "media": {"en": "Media", "ru": "Медиа", "uk": "Медіа"},
    "games": {"en": "Games", "ru": "Игры", "uk": "Ігри"},
    "finance": {"en": "Finance", "ru": "Финансы", "uk": "Фінанси"},
    "system": {"en": "System", "ru": "Система", "uk": "Система"},
    "utilities": {"en": "Utilities", "ru": "Утилиты", "uk": "Утиліти"},
    "tray": {"en": "Tray", "ru": "Трей", "uk": "Трей"},
    "time": {"en": "Time", "ru": "Время", "uk": "Час"},
    "notes": {"en": "Notes", "ru": "Заметки", "uk": "Нотатки"},
    "screenshots": {"en": "Screenshots", "ru": "Скриншоты", "uk": "Скриншоти"},
    "files": {"en": "Files", "ru": "Файлы", "uk": "Файли"},
    "monitoring": {"en": "Monitoring", "ru": "Мониторинг", "uk": "Моніторинг"},
    "keyboard": {"en": "Keyboard", "ru": "Клавиатура", "uk": "Клавіатура"},
    "ai": {"en": "AI", "ru": "ИИ", "uk": "ШІ"},
    "web": {"en": "Web", "ru": "Веб", "uk": "Веб"},
    "hardware": {"en": "Hardware", "ru": "Железо", "uk": "Залізо"},
    "linux": {"en": "Linux", "ru": "Linux", "uk": "Linux"},  # automatic, see above
    "macos": {"en": "macOS", "ru": "macOS", "uk": "macOS"},  # automatic too
}

AUTO_TAGS = {"linux", "macos"}

CATEGORY_TAG = {
    "Productivity": "productivity", "Media": "media", "Games": "games", "Finance": "finance",
    "System": "system", "Utilities": "utilities", "AI": "ai",
}

APP_TAGS = {
    "random-wheel": ["utilities", "games"],
    "save-urls": ["productivity", "web", "tray"],
    "smart-switcher": ["productivity", "keyboard"],
    "sidekick": ["ai", "productivity"],
    "fps-overlay": ["games", "monitoring"],
    "snapper": ["productivity", "screenshots", "tray"],
    "dice-roller": ["games", "utilities"],
    "planora": ["productivity", "time"],
    "timelyx": ["productivity", "time", "monitoring"],
    "chronex-launcher": ["games", "time"],
    "padyx": ["games", "hardware"],
    "thermora": ["utilities", "system", "monitoring"],
    "cashcycle": ["finance", "productivity"],
    "remindo": ["productivity", "time", "keyboard", "tray"],
    "notora": ["productivity", "notes", "files"],
    "wipely": ["utilities", "system", "files"],
    "copyra": ["productivity", "keyboard", "tray"],
    "formora": ["media", "files", "tray"],
    "nimvoro": ["utilities", "system"],
}
