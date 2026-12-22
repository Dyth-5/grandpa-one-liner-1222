import os

TEXT = (
    "HELLO. THIS IS GRANDPA. I found the caps lock and I'm keeping it. "
    "Also I beat your cousin at chess and he owes me a sandwich. Love, Grandpa"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
