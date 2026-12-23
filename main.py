import os

LINE = (
    "Sorry, I read it, drafted six replies, hated all six, and by the time "
    "I picked one you'd already seen me online liking a meme about replying faster."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
