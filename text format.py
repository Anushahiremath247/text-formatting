def upper(text):
    return text.upper()
def lower(text):
    return text.lower()
def sentence(f,text):
    return f(text)
res = sentence(upper,"kodnest")
print(res)
res = sentence(lower,"kodnest")
print(res)