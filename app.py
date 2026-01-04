import streamlit as st
import matplotlib.pyplot as plt
import random

st.set_page_config(page_title="AI Outfit & Makeup Palette", layout="centered")

st.title("🎨 AI Outfit & Makeup Color Palette")
st.write("Different outfit = different palette. As it should be 💅")

# ================= INPUTS =================

skin_tone = st.selectbox(
    "💅 Skin Tone",
    ["Very Fair","Fair","Light","Medium","Olive","Tan","Deep","Dark"]
)

occasion = st.selectbox(
    "🎉 Occasion",
    ["Daily Wear","College","Office","Party","Wedding","Festive","Date Night","Photoshoot","Vacation","Night Out"]
)

vibe = st.selectbox(
    "✨ Makeup Vibe",
    ["Natural","Soft Glam","Bold Glam","Korean","Vintage","Minimal","Luxury","Edgy","Romantic","Trendy"]
)

outfit_colors = st.multiselect(
    "👗 Outfit Colors",
    [
        "White","Black","Grey","Beige","Brown",
        "Red","Maroon","Wine","Pink",
        "Orange","Yellow","Mustard",
        "Green","Olive","Emerald","Mint",
        "Blue","Navy","Royal Blue","Teal",
        "Purple","Lavender",
        "Gold","Silver"
    ]
)

# ================= COLOR GROUP LOGIC =================

COLOR_GROUPS = {
    "Neutral": ["White","Black","Grey","Beige","Brown"],
    "Warm": ["Red","Maroon","Wine","Orange","Yellow","Mustard","Gold"],
    "Cool": ["Blue","Navy","Royal Blue","Teal","Purple","Lavender","Silver"],
    "Soft": ["Pink","Mint"],
    "Green": ["Green","Olive","Emerald"]
}

MAKEUP_LIBRARY = {
    "Neutral": {
        "Lipstick": ["#bfa5a0","#8d6e63","#a1887f"],
        "Blush": ["#e0bfb8","#f2c1b6"],
        "Eyeshadow": ["#cfcfcf","#a9a9a9"],
        "Highlighter": ["#eeeeee"]
    },
    "Warm": {
        "Lipstick": ["#8b0000","#c0392b","#e74c3c"],
        "Blush": ["#ff7675","#e17055"],
        "Eyeshadow": ["#d35400","#b9770e"],
        "Highlighter": ["#ffd700"]
    },
    "Cool": {
        "Lipstick": ["#6c3483","#5dade2","#1f618d"],
        "Blush": ["#a569bd","#85c1e9"],
        "Eyeshadow": ["#2e86c1","#1b4f72"],
        "Highlighter": ["#d6eaf8"]
    },
    "Soft": {
        "Lipstick": ["#ff9aa2","#f8a5c2"],
        "Blush": ["#ffd1dc"],
        "Eyeshadow": ["#f5eef8"],
        "Highlighter": ["#ffffff"]
    },
    "Green": {
        "Lipstick": ["#7d3c98","#1e8449"],
        "Blush": ["#a3e4d7"],
        "Eyeshadow": ["#145a32","#0b5345"],
        "Highlighter": ["#abebc6"]
    }
}

def detect_color_group(selected_colors):
    for group, colors in COLOR_GROUPS.items():
        for c in selected_colors:
            if c in colors:
                return group
    return "Neutral"

def generate_palette(colors, skin, occ):
    group = detect_color_group(colors)
    base = MAKEUP_LIBRARY[group]

    palette = {
        "Lipstick": random.choice(base["Lipstick"]),
        "Blush": random.choice(base["Blush"]),
        "Eyeshadow": random.choice(base["Eyeshadow"]),
        "Highlighter": random.choice(base["Highlighter"])
    }

    # Skin tone depth adjustment
    if skin in ["Tan","Deep","Dark"]:
        palette["Lipstick"] = "#7a0019"

    # Occasion glow logic
    if occ in ["Party","Wedding","Night Out","Festive"]:
        palette["Highlighter"] = "#ffd700"

    return palette, group

# ================= OUTPUT =================

if st.button("🚀 Generate Palette"):
    if not outfit_colors:
        st.warning("Pick at least one outfit color bestie 😭")
    else:
        shades, group = generate_palette(outfit_colors, skin_tone, occasion)

        st.subheader(f"💄 AI Palette ({group} Outfit Influence)")

        fig, ax = plt.subplots()
        for i, (name, color) in enumerate(shades.items()):
            ax.scatter(i, 1, s=4500, color=color, edgecolors="black")
            ax.text(i, 1, name, ha='center', va='center', fontsize=10)

        ax.axis("off")
        st.pyplot(fig)

        st.success("Output changed based on outfit colors. As promised 😌✨")
