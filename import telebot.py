import telebot
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import io

bot = telebot.TeleBot("7587342071:AAE_9N5_-TowtX953q7KZiG-Pj8yWlobV2Q")  # ← Замените на токен из @BotFather

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "📸 Отправь мне фото, и я добавлю красивый водяной знак!")

@bot.message_handler(content_types=['photo'])
def add_watermark(message):
    try:
        # Скачиваем фото
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        
        # Открываем изображение
        img = Image.open(io.BytesIO(downloaded_file)).convert("RGBA")
        width, height = img.size
        
        # Создаём прозрачный слой для водяного знака
        watermark = Image.new("RGBA", img.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(watermark)
        
        # Настройки шрифта (крупный и полупрозрачный)
        font_size = int(min(width, height) * 0.12)  # 10% от размера изображения
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        watermark_text = "© смешные арбузы"
        
        # НОВЫЙ СПОСОБ расчёта размера текста (для Pillow >= 9.0.0)
        bbox = draw.textbbox((0, 0), watermark_text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Позиция по центру
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        # Рисуем полупрозрачный текст (альфа=128 из 255)
        draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, 177))
        
        # Наложение водяного знака на изображение
        watermarked = Image.alpha_composite(img, watermark)
        watermarked = watermarked.convert("RGB")  # Конвертируем обратно в RGB для JPEG
        
        # Сохраняем и отправляем
        watermarked.save("watermarked.jpg")
        bot.send_photo(message.chat.id, open("watermarked.jpg", "rb"))
        
    except Exception as e:
        bot.reply_to(message, f"❌ Ошибка: {str(e)}")

print("Бот с современным водяным знаком запущен!")
bot.polling()