from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8525745794:AAFoi5FvUTzSaGmT0UyH1y9UpONwjzKHoDo"

def make_html_proxy_links(text):
    links = text.split()
    html_links = []
    for i in range(0, len(links), 2):
        part = []
        if i < len(links):
            part.append(f'<a href="{links[i]}">پروکسی</a>')
        if i + 1 < len(links):
            part.append(f'<a href="{links[i+1]}">پروکسی</a>')
        html_links.append(" | ".join(part))
    return "\n".join(html_links)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! لینک پروکسی‌ها را بفرست.\nمن برایت لینک مخفی می‌سازم.")

async def handle_links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    html_output = make_html_proxy_links(text)
    await update.message.reply_html(html_output)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, handle_links))

    app.run_polling()

if __name__ == "__main__":
    main()
