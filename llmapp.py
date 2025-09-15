import streamlit as st
from transformers import GPT2Tokenizer, GPT2Model, GPT2LMHeadModel
import torch
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
import seaborn as sns

st.title("How a Mini-Language Model Thinks")

# Input
text = st.text_input("Enter your sentence:", "AI is powerful")

# Tokenization
tokenizer = GPT2Tokenizer.from_pretrained('gpt2')
tokens = tokenizer.tokenize(text)
token_ids = tokenizer.encode(text)

st.subheader("1️⃣ Tokenization")
st.write(tokens)

# Embeddings
model = GPT2Model.from_pretrained('gpt2')
input_ids = torch.tensor([token_ids])
with torch.no_grad():
    outputs = model(input_ids)
    embeddings = outputs.last_hidden_state[0].numpy()

# Embedding viz
st.subheader("2️⃣ Embedding Visualization")
pca = PCA(n_components=2)
reduced = pca.fit_transform(embeddings)
fig, ax = plt.subplots()
ax.scatter(reduced[:,0], reduced[:,1])
for i, token in enumerate(tokens):
    ax.text(reduced[i,0]+0.01, reduced[i,1]+0.01, token, fontsize=12)
ax.set_title("Token Embeddings (PCA Projection)")
st.pyplot(fig)

# Attention weights
st.subheader("3️⃣ Self-Attention Heatmap")
with torch.no_grad():
    attn_outputs = model(input_ids, output_attentions=True)
    attn = attn_outputs.attentions[0][0,0].numpy()
fig2, ax2 = plt.subplots()
sns.heatmap(attn, xticklabels=tokens, yticklabels=tokens, cmap="viridis", ax=ax2)
ax2.set_title("Self-Attention (Layer 1, Head 1)")
st.pyplot(fig2)

# Next-token prediction
st.subheader("4️⃣ Next-Token Prediction")
lm_model = GPT2LMHeadModel.from_pretrained('gpt2')
with torch.no_grad():
    outputs = lm_model(input_ids)
    predictions = outputs.logits
next_token_logits = predictions[0, -1, :]
probs = torch.softmax(next_token_logits, dim=0)
top_k_probs, top_k_idx = torch.topk(probs, 5)
results = [(tokenizer.decode([idx]), float(prob)) for idx, prob in zip(top_k_idx, top_k_probs)]
st.write("Top next-token predictions:", results)
