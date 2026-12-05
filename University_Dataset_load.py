import pandas as pd
import random

skills_list = [
    "Python", "Java", "C++", "Machine Learning",
    "Data Analysis", "Web Development", "UI/UX",
    "Networking", "Cyber Security", "Cloud Computing",
    "Database", "Mobile Development", "Game Development",
    "DevOps", "QA", "Research", "Management",
    "Analytics", "Blockchain", "AR/VR"
]

interests = [
    # Expanded domain of interest with as many as reasonable
    "AI", "Data Science", "Software Development",
    "Cyber Security", "Design", "Cloud",
    "Networking", "Mobile Development", "Game Development",
    "DevOps", "Database", "QA", "Research",
    "Management", "Analytics", "Blockchain",
    "AR/VR", "IoT", "Robotics", "Biotech"
]

experience_levels = ["Beginner", "Intermediate", "Advanced", "Expert"]

# career_map should cover all interests declared above, assigning plausible roles
career_map = {
    "AI": ["AI Engineer", "ML Engineer", "Research Scientist"],
    "Data Science": ["Data Scientist", "Data Analyst", "BI Developer"],
    "Software Development": ["Software Engineer", "Full Stack Developer", "Backend Developer", "Frontend Developer"],
    "Cyber Security": ["Security Analyst", "Ethical Hacker", "Penetration Tester"],
    "Design": ["UI/UX Designer", "Graphic Designer", "Product Designer"],
    "Cloud": ["Cloud Engineer", "DevOps Engineer", "Site Reliability Engineer"],
    "Networking": ["Network Engineer", "Systems Administrator"],
    "Mobile Development": ["iOS Developer", "Android Developer"],
    "Game Development": ["Game Developer", "3D Artist"],
    "DevOps": ["DevOps Engineer", "Infrastructure Engineer"],
    "Database": ["Database Administrator", "Data Engineer"],
    "QA": ["QA Tester", "Automation Engineer"],
    "Research": ["Research Assistant", "Lab Technician"],
    "Management": ["Project Manager", "Product Manager"],
    "Analytics": ["Business Analyst", "Analytics Consultant"],
    "Blockchain": ["Blockchain Developer", "Smart Contract Engineer"],
    "AR/VR": ["AR/VR Developer", "3D Modeler"],
    "IoT": ["IoT Engineer", "Embedded Systems Engineer"],
    "Robotics": ["Robotics Engineer", "Automation Engineer"],
    "Biotech": ["Biotech Researcher", "Clinical Analyst"]
}

data = []

for i in range(1000):  # generate more rows for richer dataset
    skill = random.choice(skills_list)
    interest = random.choice(interests)
    experience = random.choice(experience_levels)
    cgpa = round(random.uniform(2.0, 4.0), 2)
    career = random.choice(career_map[interest])

    data.append([skill, interest, experience, cgpa, career])

df = pd.DataFrame(data, columns=[
    "Skills", "Interest", "Experience_Level", "CGPA", "Career"
])

df.to_csv("university_career_data.csv", index=False)

print("University dataset created successfully!")