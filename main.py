
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image
import numpy as np
from matplotlib.pyplot import tight_layout

sns.set_theme(style="whitegrid", palette="muted")

df = pd.read_csv("imdb_top_1000.csv", encoding="latin-1")

sns.scatterplot(data=df, x="IMDB_Rating", y="Meta_score", alpha=0.6)
plt.title("IMDB Rating vs Meta Score")
plt.xlabel("IMDB Rating")
plt.show()

# Sortiranje po zanrovima filmova top 10
top_genres = df["Genre"].value_counts().head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_genres.index, y=top_genres.values, palette="viridis")
plt.title("Top 10 žanrova filmova")
plt.xlabel("Broj filmova")
plt.tight_layout()
plt.show()

# filtiranje po zanru top 5
top_5_genres = top_genres.head(5).index
filtered_df = df[df["Genre"].isin(top_5_genres)]
plt.figure(figsize=(10, 6))
sns.boxplot(data=filtered_df, x="Genre", y="IMDB_Rating",
            palette="Set2")

sns.stripplot(data=filtered_df, x="Genre", y="IMDB_Rating", color="black", alpha=0.5)
plt.title("IMDB Rating po žanru (top 5)")
plt.xlabel("Žanr")
plt.ylabel("IMDB Rating")
plt.tight_layout()
plt.show()

df = pd.read_csv("imdb_top_1000.csv", encoding="latin-1")

df["IMDB_Rating"] = pd.to_numeric(df["IMDB_Rating"], errors="coerce")
df["Meta_score"] = pd.to_numeric(df["Meta_score"], errors="coerce")
df["Released_Year"] = pd.to_numeric(df["Released_Year"], errors="coerce")

scatter_df = df.dropna(subset=["IMDB_Rating", "Meta_score"])
sns.scatterplot(data=scatter_df, x="IMDB_Rating", y="Meta_score", alpha=0.6)
plt.title("IMDB Rating vs Meta Score")
plt.xlabel("IMDB Rating")
plt.ylabel("Meta Score")
plt.tight_layout()
plt.show()

top_genres = df["Genre"].value_counts().head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_genres.index, y=top_genres.values, palette="viridis")
plt.title("Top10 žanrova filmova")
plt.xlabel("Broj filmova")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# Popravak pokvarene slike uuap_broken


img = Image.open("uuap_POKVARENA.png")
# matrica pikesela za to i jesam ondje bio stavio u grid
arr = np.array(img)
arr = np.flipud(arr)
arr = arr[:, :, ::-1]  # BRG, RGB
fixed_img = Image.fromarray(arr)
fixed_img.save("uuap_fixed.png")
fixed_img.show()