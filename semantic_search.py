from sentence_transformers import SentenceTransformer

# Load the pre-trained model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Define the sentences
sentences = [
    "I enjoy running every morning before work",
    "I like to jog at dawn to start my day",
    "Sentence embeddings can be used for various NLP tasks"
]

# Generate embeddings for the sentences
embeddings = model.encode(sentences)

# Print sentences and their embeddings
for i, sentence in enumerate(sentences):
    print(f"Sentence: {sentence}")
    print(f"Embedding: {embeddings[i]}\n")
from sentence_transformers import SentenceTransformer, util

# Load the pre-trained model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Define the sentences
sentences = [
    "I enjoy running every morning before work",
    "I like to jog at dawn to start my day",
    "Sentence embeddings can be used for various NLP tasks"
]

# Generate embeddings for the sentences
embeddings = model.encode(sentences)

# Print sentences and their embeddings
for i, sentence in enumerate(sentences):
    print(f"Sentence: {sentence}")
    print(f"Embedding: {embeddings[i]}\n")

cosine_simisarity = util.pytorch_cos_sin(embeddings[0], embeddings[1])
print(f"Cosiine similarity between first two sentences: {cosine_similarity.item()}")

cosine_simisarity = util.pytorch_cos_sin(embeddings[0], embeddings[2])
print(f"Cosiine similarity between first and last sentences: {cosine_similarity.item()}")