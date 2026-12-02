# from sentence-transformers import SentenceTransformer
# import onnxruntime as onnx

# model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

# def vectorise()

from sentence_transformers import SentenceTransformer

# Load the model
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

# Access the underlying transformer
transformer = model[0]  # The first module is the Transformer

# Get word embeddings for a sentence
sentence = "I love reading"
tokens = model.tokenize([sentence])

# Pass tokens through the transformer
with torch.no_grad():
    outputs = transformer(**tokens)

# outputs.last_hidden_state has shape: (batch_size, sequence_length, hidden_size)
# Each row corresponds to a token (word/subword)
word_embeddings = outputs.last_hidden_state[0]  # Shape: (sequence_length, hidden_size)

# Note: The first token is usually [CLS], so skip it if you want only words
word_embeddings = word_embeddings[1:]  # Skip [CLS] token