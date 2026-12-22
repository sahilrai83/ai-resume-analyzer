"""Sample skills and jobs. Companies are fictional."""
SKILLS = {
    "language": ["Python", "Java", "C++", "JavaScript", "Go:golang", "R:r programming,rstudio"],
    "framework": ["Django", "Flask", "React:react,reactjs,react.js", "Bootstrap", "Spring Boot"],
    "database": ["SQL:sql,mysql,postgresql,sqlite", "MongoDB", "PostgreSQL"],
    "ml": ["Machine Learning", "Deep Learning", "NLP:nlp,natural language processing",
           "TensorFlow", "PyTorch", "Scikit-learn:scikit-learn,sklearn"],
    "data": ["Pandas", "NumPy", "Excel", "Power BI", "Tableau", "Statistics"],
    "web": ["HTML:html,html5", "CSS:css,css3", "REST API:rest api,rest apis,restful"],
    "tool": ["Git:git,github", "Docker", "AWS", "Linux"],
    "soft": ["Communication", "Leadership", "Teamwork:teamwork,team work", "Problem Solving:problem solving,problem-solving"],
}

# title, company, location, description, required skills
JOBS = [
    ("Python Developer", "Sample Softworks", "Indore",
     "Build and maintain Django web services and REST APIs backed by SQL databases.",
     ["Python", "Django", "SQL", "REST API", "Git", "Docker"]),
    ("Data Analyst", "Example Analytics", "Pune",
     "Analyse business data, write SQL queries and build Excel and Power BI dashboards.",
     ["Python", "SQL", "Excel", "Power BI", "Statistics", "Communication"]),
    ("ML Engineer", "Demo AI Labs", "Bengaluru",
     "Train, evaluate and deploy machine learning and NLP models in Python.",
     ["Python", "Machine Learning", "NLP", "TensorFlow", "Scikit-learn", "Docker"]),
    ("Web Developer", "Placeholder Digital", "Remote",
     "Create responsive websites and interactive front ends with Django back ends.",
     ["HTML", "CSS", "JavaScript", "Django", "Bootstrap", "Git"]),
    ("Java Developer", "Sample Softworks", "Hyderabad",
     "Develop enterprise back-end services with Java and Spring Boot.",
     ["Java", "Spring Boot", "SQL", "REST API", "Git", "Teamwork"]),
]
