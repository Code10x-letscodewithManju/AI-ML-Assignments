import string

# Simple stopwords list
stopwords = ["is", "a", "the", "and", "in", "to", "of"]

def clean_text(text):
    # Convert to lowercase
    text = text.lower()
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Tokenize (split into words)
    words = text.split()
    
    # Remove stopwords
    cleaned_words = [word for word in words if word not in stopwords]
    
    # Join back to sentence
    cleaned_text = " ".join(cleaned_words)
    
    return cleaned_text


# Test the function
sample_text = "This is a simple example to clean the TEXT, and remove punctuation!"
result = clean_text(sample_text)

print("Original Text:")
print(sample_text)

print("\nCleaned Text:")
print(result)

# output:

# Original Text:
# This is a simple example to clean the TEXT, and remove punctuation!

# Cleaned Text:
# this simple example clean text remove punctuation