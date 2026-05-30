"""Viral idea finder tool.

This file holds a list of 10 viral ideas; one of them is picked at random
on each call.
"""

import random
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

# ---------------------------------------------------------------------------
# 10 ready-made viral ideas. Add to / remove from this list anytime.
# ---------------------------------------------------------------------------
VIRAL_IDEAS = [
    "۵ اشتباه رایجی که تازه‌کارها در برنامه‌نویسی پایتون مرتکب می‌شوند",
    "چطور با هوش مصنوعی در ۱۰ دقیقه کارهای روزانه‌ات را اتوماتیک کنی",
    "۳ عادت صبحگاهی که بهره‌وری‌ات را دو برابر می‌کند",
    "حقایقی درباره‌ی هوش مصنوعی که هیچ‌کس به تو نمی‌گوید",
    "چگونه در یک ماه یک مهارت جدید یاد بگیری (روش عملی)",
    "ابزارهای رایگانی که مثل یک تیم حرفه‌ای کنارت کار می‌کنند",
    "اشتباهاتی که باعث می‌شود محتوای تو دیده نشود",
    "داستان موفقیتی که نشان می‌دهد شروع دیر هیچ‌وقت دیر نیست",
    "۷ میان‌بر صفحه‌کلید که در کارت زمان زیادی ذخیره می‌کند",
    "چرا اکثر مردم در یادگیری شکست می‌خورند و راه‌حلش چیست",
]


def get_viral_idea() -> str:
    """Pick and return a random viral idea from the list."""
    return random.choice(VIRAL_IDEAS)


if __name__ == "__main__":
    # Quick test
    print("ایده‌ی انتخاب‌شده:", get_viral_idea())
