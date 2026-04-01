import pandas as pd

df = pd.read_csv("plant_growth_dataset.csv")

df["image_path"] = "static/images/" + df["crop"].str.lower() + ".png"

df.to_csv("crop_dataset_final.csv", index=False)

print("✅ Image paths added successfully!")