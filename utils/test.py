word1=input()
word2=input()
# Concatenate the words directly with a newline between each letter
combined = list(word1 + word2)
    
    # Join the letters with newlines for vertical concatenation
result = "\n"
result += "\n".join(combined)
    
print(result)