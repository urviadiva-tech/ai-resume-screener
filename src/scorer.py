from sentence_transformers import SentenceTransformer  # Local deep learning model for text embeddings
from sklearn.metrics.pairwise import cosine_similarity  # Math function to measure similarity between vectors
from src.parser import parse_resume # Import our Phase 1 resume parser

# Load the pre-trained embedding model (downloads once, then runs 100% locally)
model = SentenceTransformer("all-MiniLM-L6-v2")

def calculate_match_score(resume_text: str, job_description: str) -> float:
    # Convert both the resume and job description into numerical vectors (embeddings)
    embeddings = model.encode([resume_text, job_description])
    
    # Calculate cosine similarity between the two vectors (returns a value between -1 and 1)
    similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    
    # Convert the similarity into a clean 0 to 100 percentage score
    score = round(max(0.0, float(similarity)) * 100, 2)
    return score

# Test block: Runs when you execute this file directly
if __name__ == "__main__":
    sample_resume = parse_resume("data/sample_resume.pdf")
    
    sample_jd = """
    Looking for a Data Science Intern skilled in Python, SQL, Machine Learning, 
    NLP, and Data Visualization to build predictive models and analyze real-world data.
    """
    
    match_percentage = calculate_match_score(sample_resume, sample_jd)
    print(f"Semantic Match Score: {match_percentage}%")
