import os

TEXT = "You water me once a month and call it love; I've seen cacti with better relationships."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)




