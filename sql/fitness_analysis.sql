CREATE DATABASE fitness_analysis;
USE fitness_analysis;
CREATE TABLE fitness_data (
Id BIGINT,
ActivityDate DATE,
TotalSteps INT,
TotalDistance FLOAT,
TrackerDistance FLOAT,
LoggedActivitiesDistance FLOAT,
VeryActiveDistance FLOAT,
ModeratelyActiveDistance FLOAT,
LightActiveDistance FLOAT,
SedentaryActiveDistance FLOAT,
VeryActiveMinutes INT,
FairlyActiveMinutes INT,
LightlyActiveMinutes INT,
SedentaryMinutes INT,
Calories INT,
StepTotal INT,
TotalSleepRecords INT,
TotalMinutesAsleep INT,
TotalTimeInBed INT
);
SELECT *
FROM fitness_data
LIMIT 10;

-- SQL Analysis
-- 1) Average Steps per User
SELECT Id,
AVG(TotalSteps) AS avg_steps
FROM fitness_data
GROUP BY Id
ORDER BY avg_steps DESC;

-- 2) Average Calories Burned
SELECT AVG(Calories) AS avg_calories
FROM fitness_data;

-- 3) Activity Level Distribution
SELECT
AVG(VeryActiveMinutes) AS very_active,
AVG(FairlyActiveMinutes) AS fairly_active,
AVG(LightlyActiveMinutes) AS lightly_active,
AVG(SedentaryMinutes) AS sedentary
FROM fitness_data;

-- 4) Steps vs Calories
SELECT
TotalSteps,
Calories
FROM fitness_data
ORDER BY TotalSteps DESC;

-- 5) Sleep vs Activity
SELECT
AVG(TotalMinutesAsleep) AS avg_sleep,
AVG(TotalSteps) AS avg_steps
FROM fitness_data;

-- 6) Most Active Days
SELECT ActivityDate,
SUM(TotalSteps) AS total_steps
FROM fitness_data
GROUP BY ActivityDate
ORDER BY total_steps DESC;

-- 7) Average Sleep Time
SELECT AVG(TotalMinutesAsleep)/60 AS avg_sleep_hours
FROM fitness_data;