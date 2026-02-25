from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
student_skills=["python","java"]
job_skills=["java","python"]
a = TfidfVectorizer()
b = a.fit_transform(student_skills,job_skills)
c = cosine_similarity(b[0],b[1])
print(c)
