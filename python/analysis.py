import pandas as pd

activity = pd.read_csv("raw_data/dailyActivity_merged.csv")
calories = pd.read_csv("raw_data/dailyCalories_merged.csv")
steps = pd.read_csv("raw_data/dailySteps_merged.csv")
intensity = pd.read_csv("raw_data/dailyIntensities_merged.csv")
sleep = pd.read_csv("raw_data/sleepDay_merged.csv")

print(activity.head())
print(calories.head())
print(steps.head())
print(intensity.head())
print(sleep.head())
print(activity.columns)
print(calories.columns)
print(steps.columns)
print(intensity.columns)
print(sleep.columns)

calories.rename(columns={"ActivityDay": "ActivityDate"}, inplace=True)

steps.rename(columns={"ActivityDay": "ActivityDate"}, inplace=True)

intensity.rename(columns={"ActivityDay": "ActivityDate"}, inplace=True)

sleep.rename(columns={"SleepDay": "ActivityDate"}, inplace=True)

activity["ActivityDate"] = pd.to_datetime(activity["ActivityDate"])
calories["ActivityDate"] = pd.to_datetime(calories["ActivityDate"])
steps["ActivityDate"] = pd.to_datetime(steps["ActivityDate"])
intensity["ActivityDate"] = pd.to_datetime(intensity["ActivityDate"])
sleep["ActivityDate"] = pd.to_datetime(sleep["ActivityDate"])

df = activity.merge(calories, on=["Id","ActivityDate"], how="left")
df = df.merge(steps, on=["Id","ActivityDate"], how="left")
df = df.merge(intensity, on=["Id","ActivityDate"], how="left")
df = df.merge(sleep, on=["Id","ActivityDate"], how="left")

print(df.head())
print(df.shape)
print("Missing values before cleaning:")
print(df.isnull().sum())
df = df.drop_duplicates()
df = df.dropna(subset=["TotalMinutesAsleep"])
print("Shape after removing missing sleep rows:")
print(df.shape)

print(df.columns)

df = df.drop(columns=[
    "Calories_y",
    "SedentaryMinutes_y",
    "LightlyActiveMinutes_y",
    "FairlyActiveMinutes_y",
    "VeryActiveMinutes_y",
    "SedentaryActiveDistance_y",
    "LightActiveDistance_y",
    "ModeratelyActiveDistance_y",
    "VeryActiveDistance_y"
])
df = df.loc[:, ~df.columns.str.endswith('_y')]
df = df.rename(columns={
    "Calories_x": "Calories",
    "SedentaryMinutes_x": "SedentaryMinutes",
    "LightlyActiveMinutes_x": "LightlyActiveMinutes",
    "FairlyActiveMinutes_x": "FairlyActiveMinutes",
    "VeryActiveMinutes_x": "VeryActiveMinutes",
    "LightActiveDistance_x": "LightActiveDistance",
    "ModeratelyActiveDistance_x": "ModeratelyActiveDistance",
    "VeryActiveDistance_x": "VeryActiveDistance"
})
print(df.columns)

df.to_csv("cleaned_data/fitness_cleaned_data.csv", index=False)