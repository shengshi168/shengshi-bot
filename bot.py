from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

import time

# ===================================
# 机器人 TOKEN
# ===================================
TOKEN = "8514717925:AAHZyvk69O-QKdL1uWMuoZ2ukVD0u3i4G4g"

# ===================================
# 首页图片链接
# ===================================
PHOTO_URL = "https://i.ibb.co/ZpjmZffk/D730-EDA4-A597-4057-A2-A5-97-D58864-CB38.png"

# ===================================
# 客服链接
# ===================================
CUSTOMER_URL = "https://t.me/tnjt168"

# ===================================
# 官方频道
# ===================================
CHANNEL_URL = "https://t.me/tieniu_1688"

# ===================================
# 官方公群
# ===================================
GROUP_URL = "https://t.me/+yjf_HfCuEjA0YTRl"

# ===================================
# 安全系统
# ===================================
user_last_message = {}

BLOCK_WORDS = [
    "http://",
    "https://",
    ".exe",
    ".apk",
    "病毒",
    "木马",
]


# ===================================
# 主菜单按钮
# ===================================
def main_keyboard():

    keyboard = [

        [
            InlineKeyboardButton(
                "📞 在线客服",
                url=CUSTOMER_URL
            ),

            InlineKeyboardButton(
                "📢 官方频道",
                url=CHANNEL_URL
            ),
        ],

        [
            InlineKeyboardButton(
                "👥 官方公群",
                url=GROUP_URL
            ),
        ],

        [
            InlineKeyboardButton(
                "🔥 人气扶持",
                callback_data="hot"
            ),

            InlineKeyboardButton(
                "🎁 礼物互动",
                callback_data="gift"
            ),
        ],

        [
            InlineKeyboardButton(
                "📈 流量推广",
                callback_data="traffic"
            ),

            InlineKeyboardButton(
                "👥 团队招募",
                callback_data="team"
            ),
        ],

        [
            InlineKeyboardButton(
                "🎓 新人培训",
                callback_data="train"
            ),

            InlineKeyboardButton(
                "🤝 资源对接",
                callback_data="resource"
            ),
        ],

    ]

    return InlineKeyboardMarkup(keyboard)


# ===================================
# /start
# ===================================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = (
        "🔥 欢迎来到铁牛传媒服务中心 🔥\n\n"

        "本团队专注：\n"
        "• 主播人气扶持\n"
        "• 礼物互动推广\n"
        "• 短视频流量推广\n"
        "• 团队招募培训\n"
        "• 平台资源对接\n\n"

        "请选择下方服务功能。"
    )

    await update.message.reply_photo(
        photo=PHOTO_URL,
        caption=text,
        reply_markup=main_keyboard()
    )


# ===================================
# 按钮功能
# ===================================
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    # 人气扶持
    if query.data == "hot":

        await query.message.reply_text(
            "🔥 主播人气扶持\n\n"
            "支持直播间互动运营、氛围提升、在线人气优化。"
        )

    # 礼物互动
    elif query.data == "gift":

        await query.message.reply_text(
            "🎁 礼物互动推广\n\n"
            "支持直播互动推广与直播间活跃氛围运营。"
        )

    # 流量推广
    elif query.data == "traffic":

        await query.message.reply_text(
            "📈 短视频流量推广\n\n"
            "支持短视频推广、账号运营与流量扶持。"
        )

    # 团队招募
    elif query.data == "team":

        await query.message.reply_text(
            "👥 团队招募\n\n"
            "长期招募运营人员、主播、推广人员加入团队。"
        )

    # 新人培训
    elif query.data == "train":

        await query.message.reply_text(
            "🎓 新人培训\n\n"
            "提供新人入门培训与直播运营教学。"
        )

    # 资源对接
    elif query.data == "resource":

        await query.message.reply_text(
            "🤝 平台资源对接\n\n"
            "提供传媒资源、主播资源、渠道资源对接服务。"
        )


# ===================================
# 自动回复 + 安全系统
# ===================================
async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id
    text_msg = update.message.text

    current_time = time.time()

    # =========================
    # 防刷屏
    # =========================
    if user_id in user_last_message:

        if current_time - user_last_message[user_id] < 2:

            await update.message.reply_text(
                "⚠️ 消息发送过快，请稍后再试。"
            )

            return

    user_last_message[user_id] = current_time

    # =========================
    # 防恶意内容
    # =========================
    for word in BLOCK_WORDS:

        if word.lower() in text_msg.lower():

            await update.message.reply_text(
                "⛔ 检测到风险内容，消息已被拦截。"
            )

            return

    # =========================
    # 防垃圾长文本
    # =========================
    if len(text_msg) > 500:

        await update.message.reply_text(
            "⚠️ 消息过长，请重新发送。"
        )

        return

    # =========================
    # 自动秒回
    # =========================
    reply_text = (
        "🔥 铁牛传媒客服系统已收到您的消息\n\n"

        "客服正在为您处理，请稍候。\n\n"

        "如需快速处理：\n"
        "请点击首页在线客服。"
    )

    await update.message.reply_text(reply_text)


# ===================================
# 启动机器人
# ===================================
def main():

    app = ApplicationBuilder().token(TOKEN).build()

    # /start
    app.add_handler(
        CommandHandler("start", start)
    )

    # 按钮
    app.add_handler(
        CallbackQueryHandler(button_click)
    )

    # 自动回复
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            auto_reply
        )
    )

    print("机器人已启动...")

    app.run_polling()


if __name__ == "__main__":
    main()