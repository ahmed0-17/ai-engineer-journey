import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
def tokenizer(text: str) -> int:
    tokens = encoding.encode(text)
    return len(tokens)




print(tokenizer("Hello"))
print(tokenizer("Hello Hello Hello"))
print(tokenizer("Hello, world!"))