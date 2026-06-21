# Penguin Data Visualization Project

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Penguins Data (2).csv")

# Display data
print(df.head())
print(df.info())

# Remove missing values needed for plotting
data = df.dropna(subset=[
    "Culmen Length (mm)",
    "Culmen Depth (mm)",
    "Body Mass (g)"
])


# ------------------------------------------------
# 1. Scatter Plot: Culmen Length vs Body Mass
# ------------------------------------------------

plt.figure(figsize=(8,5))
plt.scatter(
    data["Culmen Length (mm)"],
    data["Body Mass (g)"]
)

plt.title("Scatter Plot: Culmen Length vs Body Mass")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")
plt.show()



# ------------------------------------------------
# 2. Scatter Plot: Culmen Depth vs Body Mass
# ------------------------------------------------

plt.figure(figsize=(8,5))

plt.scatter(
    data["Culmen Depth (mm)"],
    data["Body Mass (g)"]
)

plt.title("Scatter Plot: Culmen Depth vs Body Mass")
plt.xlabel("Culmen Depth (mm)")
plt.ylabel("Body Mass (g)")
plt.show()



# ------------------------------------------------
# 3. Pair Plot: Relationship between all features
# ------------------------------------------------

sns.pairplot(
    data,
    vars=[
        "Culmen Length (mm)",
        "Culmen Depth (mm)",
        "Flipper Length (mm)",
        "Body Mass (g)"
    ],
    hue="Species"
)

plt.show()



# ------------------------------------------------
# 4. Area Graph: Culmen Length vs Body Mass
# ------------------------------------------------

area_data = data.sort_values(
    "Culmen Length (mm)"
)

plt.figure(figsize=(8,5))

plt.fill_between(
    area_data["Culmen Length (mm)"],
    area_data["Body Mass (g)"]
)

plt.plot(
    area_data["Culmen Length (mm)"],
    area_data["Body Mass (g)"]
)

plt.title("Area Graph: Culmen Length vs Body Mass")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")

plt.show()