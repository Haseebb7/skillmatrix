import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

DATASET_PATH = 'data/skills_dataset.csv'

def load_and_train_model():
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(f"Dataset not found at {DATASET_PATH}. Please run generate_data.py first.")
    
    df = pd.DataFrame(pd.read_csv(DATASET_PATH))
    
    # Combine relevant columns into a single 'text' feature for TF-IDF
    features = ['Qualifications', 'Skills', 'Certifications', 'Interests', 'Languages', 'Subjects']
    
    # Handle NaNs
    for col in features:
        df[col] = df[col].fillna('')
        
    df['combined_features'] = df[features].apply(lambda row: ' '.join(row.values.astype(str)), axis=1)
    
    # Initialize TF-IDF Vectorizer
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(df['combined_features'])
    
    return df, vectorizer, tfidf_matrix

def recommend_skill(user_input):
    """
    user_input: dictionary containing Qualifications, Skills, Certifications, Interests, Languages, Subjects
    returns: dictionary containing Recommended_Skill, Recommended_Project, Explanation
    """
    df, vectorizer, tfidf_matrix = load_and_train_model()
    
    # Process user input into the same format
    user_text = ' '.join(str(user_input.get(k, '')) for k in ['Qualifications', 'Skills', 'Certifications', 'Interests', 'Languages', 'Subjects', 'Preferred_Skill'])
    
    # Transform user text
    user_tfidf = vectorizer.transform([user_text])
    
    # Compute similarity between user and dataset
    similarity_scores = cosine_similarity(user_tfidf, tfidf_matrix)
    
    # Find the index of the highest score
    best_match_idx = similarity_scores.argmax()
    
    # Retrieve recommendation
    best_match = df.iloc[best_match_idx]
    
    match_score = similarity_scores[0][best_match_idx]
    
    import ast
    try:
        project_data = ast.literal_eval(best_match.get('Recommended_Project', '[]'))
    except (ValueError, SyntaxError):
        project_data = [best_match.get('Recommended_Project', 'N/A')]

    return {
        'Recommended_Skill': best_match.get('Recommended_Skill', 'N/A'),
        'Recommended_Project': project_data,
        'Explanation': best_match.get('Explanation', 'No explanation available.'),
        'Match_Score': round(match_score * 100, 2)
    }
