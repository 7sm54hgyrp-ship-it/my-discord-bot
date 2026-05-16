import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TOKEN = os.getenv("DISCORD_TOKEN")  # آمن، لا تكشفه
    PREFIX = "!"                        # بادئة الأوامر النصية (إن وجدت)
    OWNER_ID = 1234567890               # ضع ID حسابك
    COLOR = 0x3498db                    # لون افتراضي للـ embeds