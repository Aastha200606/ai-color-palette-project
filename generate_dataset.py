import pandas as pd
import random

occasions = [
    "College", "Party", "Wedding", "Casual", "Photoshoot",
    "Beach", "Office", "Gym", "Date", "Club", "Festival"
]

outfit_types = [
    "Dress", "Top", "Jeans", "Hoodie", "Saree", "Lehenga",
    "Blazer", "Skirt", "Jumpsuit", "Lounge", "Crop Top"
]

colors = [
    "Red", "Pink", "Blue", "Black", "White", "Grey", "Beige",
    "Gold", "Silver", "Green", "Olive", "Lavender", "Peach",
    "Yellow", "Orange", "Maroon", "Plum", "Emerald", "Teal",
    "Brown", "Cream", "Navy", "Coral", "Mint", "Turquoise"
]

skin_tones = ["Fair", "Medium", "Deep", "Olive", "Tan"]
undertones = ["Warm", "Cool", "Neutral"]

palette_rules = {
    "College": "Fresh Minimal",
    "Office": "Office Neutral",
    "Party": "Glam Dark",
    "Club": "Bold Jewel",
    "Wedding": "Festive Pop",
    "Festival": "Festive Pop",
    "Date": "Date Night Rose",
    "Beach": "Beach Bright",
    "Photoshoot": "Soft Pastel",
    "Gym": "Street Cool",
    "Casual": "Street Cool"
}

data = []

for _ in range(600):  # dataset size
    occasion = random.choice(occasions)
    outfit = random.choice(outfit_types)
    color = random.choice(colors)
    skin = random.choice(skin_tones)
    undertone = random.choice(undertones)
    palette = palette_rules.get(occasion, "Fresh Minimal")

    data.append([
        occasion, outfit, color, skin, undertone, palette
    ])

df = pd.DataFrame(data, columns=[
    "occasion", "outfit_type", "outfit_color",
    "skin_tone", "undertone", "palette"
])

df.to_csv("dataset.csv", index=False)
print("dataset.csv generated successfully 💅")
