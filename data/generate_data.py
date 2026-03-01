import pandas as pd
import random

roles = [
    "Data Analyst",
    "Data Scientist",
    "Business Analyst",
    "Python Developer",
    "Machine Learning Engineer"
]

locations = [
    "Bangalore",
    "Hyderabad",
    "Mumbai",
    "Delhi",
    "Remote"
]

experience_levels = [
    "Entry",
    "Mid",
    "Senior"
]

skills = [
    "Python", "SQL", "Power BI", "Excel",
    "Machine Learning", "Tableau", "Statistics"
]

data = []

for _ in range(500):
    role = random.choice(roles)
    location = random.choice(locations)
    experience = random.choice(experience_levels)
    salary = random.randint(400000, 2500000)
    skill = random.choice(skills)

    data.append([role, location, experience, salary, skill])

df = pd.DataFrame(data, columns=[
    "Role", "Location", "Experience", "Salary", "Skill"
])

df.to_csv("jobs.csv", index=False)

print("Dataset generated successfully!")