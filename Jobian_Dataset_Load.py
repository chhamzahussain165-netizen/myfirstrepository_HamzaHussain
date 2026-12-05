import pandas as pd
import random

fields = [
    "Software", "Networking", "Design", "Cloud", "Security",
    "Data", "DevOps", "QA", "Management", "Research"
]

skills = [
    "Python", "Linux", "UI Design",
    "AWS", "Ethical Hacking", "React",
    "SQL", "Docker", "Kubernetes",
    "Terraform", "Photoshop", "Illustrator",
    "Java", "C++", "Node.js", "Angular",
    "Swift", "Kotlin"
]

interests = [
    "Management", "Technical Growth", "Research", "Freelancing",
    "Entrepreneurship", "Mentoring", "Innovation",
    "Community", "Open Source", "Teaching"
]

career_suggestions = [
    "Senior Developer", "Project Manager",
    "Cloud Architect", "Security Consultant",
    "Tech Lead", "Freelancer",
    "Consultant", "Architect", "Startup Founder",
    "Trainer", "Research Analyst"
]

data = []

for i in range(500):  # larger dataset for improved variety
    field = random.choice(fields)
    skill = random.choice(skills)
    experience = random.randint(0, 10)
    interest = random.choice(interests)
    suggestion = random.choice(career_suggestions)

    data.append([field, skill, experience, interest, suggestion])

df = pd.DataFrame(data, columns=[
    "Current_Field", "Skills",
    "Experience_Years", "Interest", "Suggested_Role"
])

df.to_csv("jobian_data.csv", index=False)

print("Jobian dataset created successfully!")