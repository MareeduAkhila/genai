from transformers import AutoTokenizer
a = AutoTokenizer.from_pretrained("bert-base-uncased")
text = "What is AI ?"
b = a.tokenize(text)
c = a.convert_tokens_to_ids(b)
print(a)
print(b)
print(c)