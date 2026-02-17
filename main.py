import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import random

# ==========================================
# 1. THE DATASET 
# ==========================================
# In a real project, you'd use: df = pd.read_csv('your_study_data.csv')
data = {
    'topic': ['Biology', 'Astronomy', 'Chemistry', 'History', 'Physics'],
    'content': [
        "The mitochondria is the powerhouse of the cell, where ATP is produced through respiration.",
        "The solar system has eight planets. Jupiter is the largest planet and has a Great Red Spot.",
        "An atom consists of a nucleus containing protons and neutrons, with electrons orbiting outside.",
        "The Industrial Revolution began in Great Britain in the 18th century and shifted manufacturing to factories.",
        "Newton's First Law states that an object at rest stays at rest unless acted upon by an external force."
    ]
}

df = pd.DataFrame(data)

# ==========================================
# 2. THE AI STUDY BUDDY ENGINE
# ==========================================
class AIStudyBuddy:
    def __init__(self, dataframe):
        self.df = dataframe
        # We use Tfidf to turn text into meaningful numerical vectors
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df['content'])

    def find_relevant_note(self, query):
        """Finds the most relevant study note based on a user query."""
        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix)
        best_index = np.argmax(similarities)
        
        # If the similarity is too low, the AI admits it doesn't know
        if similarities[0][best_index] < 0.1:
            return "I couldn't find a specific match in your notes. Try a different keyword!"
        
        return self.df.iloc[best_index]['content']

    def generate_quiz(self, content):
        """Automatically creates a fill-in-the-blank flashcard from a note."""
        words = content.split()
        # Filter for important words (longer than 5 letters) to hide
        important_words = [w.strip('.,') for w in words if len(w) > 5]
        
        if not important_words:
            return "Content too short for a quiz."
            
        secret_word = random.choice(important_words)
        question = content.replace(secret_word, "__________")
        
        return {
            "Question": question,
            "Answer": secret_word
        }

# ==========================================
# 3. EXECUTION (The Interactive Part)
# ==========================================
if __name__ == "__main__":
    # Initialize our AI
    buddy = AIStudyBuddy(df)

    print("--- 🎓 Welcome to AI-Powered Study Buddy ---")
    print("Commands: 'ask', 'quiz', 'exit'\n")

    while True:
        user_choice = input("What would you like to do? ").lower()

        if user_choice == 'exit':
            print("Happy studying! Goodbye.")
            break

        elif user_choice == 'ask':
            query = input("Enter your study question: ")
            explanation = buddy.find_relevant_note(query)
            print(f"\n[AI Explanation]: {explanation}\n")

        elif user_choice == 'quiz':
            # Pick a random note to quiz the student on
            random_note = random.choice(df['content'])
            quiz = buddy.generate_quiz(random_note)
            
            print(f"\n[FLASHCARD]: {quiz['Question']}")
            input("Press Enter to see the answer...")
            print(f"[ANSWER]: {quiz['Answer']}\n")

        else:
            print("Please choose 'ask', 'quiz', or 'exit'.")