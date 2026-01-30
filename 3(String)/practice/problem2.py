letter = """Dear <|Name|>, 
         You are selected! 
         <|Date|>"""
print(letter.replace("<|Name|>", "Prince").replace("<|Date|>", "1/18/2026"))
print(letter)