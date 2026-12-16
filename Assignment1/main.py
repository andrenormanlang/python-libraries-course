import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("housing.csv")

# 1. How many geographical units are there in the dataset?
print("Number of geographical units:", len(df)) #default: header=0

# 2. What is the mean house value among all “Ocean_proximity” categories?
mean_value = df["median_house_value"].mean() # the panda .mean() function calculates the ordinary average of the median_house_value column
print(f"Mean house value (all categories): {mean_value:.0f}") #Rounded to the nearest integer

# 3. What is the mean house value in each “Ocean_proximity” category?
# What the code does:
# groupby("ocean_proximity") splits the 20,640 rows into five groups, one per category.
# ["median_house_value"] picks the column to calculate on.
# .mean() calculates the average separately for each group.
# .sort_values(ascending=False) lists the most expensive category first.
mean_by_category = (
    df.groupby("ocean_proximity")["median_house_value"]
      .mean()
      .sort_values(ascending=False)
)
print(mean_by_category.round(0))

# 4. What can you tell about the differences between the mean and median values?
overall_mean = df["median_house_value"].mean()
overall_median = df["median_house_value"].median()
print(f"Overall mean:   ${overall_mean:,.0f}")
print(f"Overall median: ${overall_median:,.0f}")
print(f"Difference:     ${overall_mean - overall_median:,.0f}")

comparison = df.groupby("ocean_proximity")["median_house_value"].agg(["mean", "median"])
comparison["difference"] = comparison["mean"] - comparison["median"]
comparison["difference_%"] = comparison["difference"] / comparison["median"] * 100
print(comparison.sort_values("mean", ascending=False).round(0))

# 5. Create histograms for the following columns: “households”, “median_income”, “housing_median_age” and “median_house_value”.
# 6. What can you highlight in these graphs? Specifically focus on end of the “housing_median_age” and “median_house_value” graphs. What do you think about the magnitude of the values in “median_house_value”?
# 7. In which category are the most expensive and the largest houses typically located? In which category are the least expensive and smallest houses typically located?
# 8. What can you tell about the quality of houses in each “Ocean_proximity” category? (e.g., the age of the houses, the number of rooms)
# 9. What can you tell about the demographic living in each “Ocean_proximity” category? (e.g., population, households, median income)
# 10. Are there any other interesting observations and questions you can come up with regarding this dataset?


