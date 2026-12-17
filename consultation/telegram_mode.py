"""Интеграция в Telegram-бот для фикса неудачного проекта.

Добавь как режим в telegram_app/bot.py или вызывай отдельно.
"""

from volume_transformer import VolumeTransformer

def handle_consultation(user_text: str) -> str:
    vt = VolumeTransformer()
    # Простой парсинг: первая строка — момент, остальное — решение
    parts = user_text.strip().split("\n", 1)
    moment = parts[0] if parts else "Микро-момент"
    decision = parts[1] if len(parts) > 1 else "Жить в своём объёме"
    
    result = vt.transform_moment(moment, decision)
    return vt.to_telegram_message(result)

# Пример использования в боте:
# if text.startswith("/consult") or "консультация" in text.lower():
#     reply = handle_consultation(text)
#     await message.answer(reply)
