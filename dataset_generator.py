
import pandas as pd

crops = [
"Chilli","Carrot","Tomato","Potato","Onion","Garlic","Spinach",
"Cabbage","Cauliflower","Brinjal","Capsicum","Cucumber","Pumpkin",
"Radish","Beetroot","Peas","Beans","Corn","Wheat","Rice",
"Barley","Millet","Sorghum","Soybean","Groundnut","Mustard",
"Sunflower","Cotton","Sugarcane","Tea","Coffee","Banana",
"Mango","Apple","Orange","Papaya","Guava","Pomegranate",
"Strawberry","Watermelon","Muskmelon","Turmeric","Ginger",
"Coriander","Fenugreek","Mint","Basil","Lettuce","Broccoli"
]

stages = [
"Seed",
"Germination",
"Vegetative",
"Flowering",
"Harvesting"
]

rows = []

for crop in crops:
    for stage in stages:
        rows.append([
            crop,
            stage,
            "20-30°C",
            "Moderate",
            "Organic Compost",
            "Neem Oil",
            "Loamy Soil",
            "Varies"
        ])

columns = [
"crop",
"stage",
"temperature",
"water",
"fertilizer",
"pesticide",
"soil",
"duration"
]

pd.DataFrame(rows, columns=columns).to_csv("plant_growth_dataset.csv", index=False)

print("Dataset created successfully!")
