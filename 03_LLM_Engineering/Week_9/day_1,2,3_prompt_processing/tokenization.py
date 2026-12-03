import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
def tokenizer(text: str) -> int:
    tokens = encoding.encode(text)
    return len(tokens)



