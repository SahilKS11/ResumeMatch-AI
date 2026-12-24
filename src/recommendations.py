
def generate_recommendations(missing_skills):

    recommendations = {
        "Python": "Practice Python basics, functions, and OOP concepts.",
        "Machine Learning": "Learn supervised and unsupervised learning algorithms.",
        "Deep Learning": "Study neural networks and deep learning fundamentals.",
        "NLP": "Learn text preprocessing and Natural Language Processing.",
        "Data Analysis": "Practice analyzing datasets using Python.",
        "Data Science": "Learn data cleaning, visualization, and statistics.",
        "Pandas": "Practice data manipulation using Pandas.",
        "NumPy": "Learn arrays and numerical operations using NumPy.",
        "Scikit-learn": "Build machine learning models using Scikit-learn.",
        "TensorFlow": "Explore neural network development using TensorFlow.",
        "PyTorch": "Practice building deep learning models using PyTorch.",
        "SQL": "Practice SQL queries and database operations.",
        "MySQL": "Learn database creation and MySQL queries.",
        "Git": "Learn version control using Git and GitHub.",
        "HTML": "Learn the structure of web pages using HTML.",
        "CSS": "Practice styling web pages using CSS.",
        "JavaScript": "Learn JavaScript fundamentals and DOM manipulation.",
        "Flask": "Build simple web applications using Flask.",
        "FastAPI": "Learn how to build REST APIs using FastAPI."
    }

    suggested_skills = {}

    for skill in missing_skills:

        if skill in recommendations:
            suggested_skills[skill] = recommendations[skill]

        else:
            suggested_skills[skill] = (
                f"Learn the fundamentals of {skill} "
                "and practice with a small project."
            )

    return suggested_skills
