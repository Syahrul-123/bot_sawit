from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler
import datetime
import os

import os
TOKEN = "8790785375:AAGSwEo56YfftssJzn59nwEnnkfbw271sWA"

data_kebun = []

# STATE
JENIS, TANGGAL, BLOK, JUMLAH = range(4)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌴 Bot Pencatatan Kebun Sawit\n\n"
        "/tambah\n"
        "/riwayat"
    )

async def tambah(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Masukkan jenis kegiatan (pupuk / racun):")
    return JENIS

async def input_jenis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["jenis"] = update.message.text
    await update.message.reply_text("Masukkan nama pupuk/racun:")
    return TANGGAL

async def input_tanggal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["nama"] = update.message.text
    await update.message.reply_text("Masukkan blok kebun:")
    return BLOK

async def input_blok(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["blok"] = update.message.text
    await update.message.reply_text("Masukkan jumlah (contoh: 50 kg):")
    return JUMLAH

async def input_jumlah(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["jumlah"] = update.message.text

    data_kebun.append({
        "tanggal": datetime.datetime.now().strftime("%d-%m-%Y"),
        "jenis": context.user_data["jenis"],
        "nama": context.user_data["nama"],
        "blok": context.user_data["blok"],
        "jumlah": context.user_data["jumlah"],
    })

    await update.message.reply_text("✅ Data berhasil disimpan!")
    return ConversationHandler.END

async def riwayat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not data_kebun:
        await update.message.reply_text("Belum ada data.")
        return

    text = "📋 Riwayat Kegiatan:\n\n"
    for item in data_kebun:
        text += f"{item['tanggal']} | {item['jenis']} | {item['nama']} | Blok {item['blok']} | {item['jumlah']}\n"

    await update.message.reply_text(text)

app = ApplicationBuilder().token(TOKEN).build()

conv_handler = ConversationHandler(
    entry_points=[CommandHandler("tambah", tambah)],
    states={
        JENIS: [MessageHandler(filters.TEXT & ~filters.COMMAND, input_jenis)],
        TANGGAL: [MessageHandler(filters.TEXT & ~filters.COMMAND, input_tanggal)],
        BLOK: [MessageHandler(filters.TEXT & ~filters.COMMAND, input_blok)],
        JUMLAH: [MessageHandler(filters.TEXT & ~filters.COMMAND, input_jumlah)],
    },
    fallbacks=[]
)

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("riwayat", riwayat))
app.add_handler(conv_handler)

if __name__ == "__main__":
    app.run_polling()