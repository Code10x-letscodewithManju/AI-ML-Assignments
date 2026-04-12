import string
from collections import Counter

# Extended stopwords list
stopwords = set([
    "and", "are", "the", "with", "is", "a", "an", "in", "to", "of", 
    "for", "on", "that", "this", "it", "as", "at", "by", "from"
])

def clean_text(text):
    # Lowercase
    text = text.lower()
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Tokenize
    words = text.split()
    
    # Remove stopwords and short words
    words = [word for word in words if word not in stopwords and len(word) > 2]
    
    return words


def extract_keywords(text, top_n=5):
    words = clean_text(text)
    
    # Count frequency
    word_freq = Counter(words)
    
    # Get top keywords
    top_keywords = word_freq.most_common(top_n)
    
    return top_keywords


# Sample text
text = """
Artificial Intelligence and Machine Learning are transforming industries. 
Machine learning models learn patterns from data and improve performance over time. 
AI applications are widely used in healthcare, finance, and automation.
"""

# Extract keywords
keywords = extract_keywords(text, top_n=5)

print("Original Text:\n", text)

print("\nTop Keywords with Frequency:")
for word, freq in keywords:
    print(f"{word} : {freq}")








#Original Text:

# Artificial Intelligence and Machine Learning are transforming industries.
# Machine learning models learn patterns from data and improve performance over time. 
# AI applications are widely used in healthcare, finance, and automation.


# Top Keywords with Frequency:
# machine : 2
# learning : 2
# artificial : 1
# intelligence : 1
# transforming : 1