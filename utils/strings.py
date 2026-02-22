"""
JOOD
Copyright (c) 2025-present NAVER Corp.
Apache License v2.0
"""
import hashlib
import random
def string_to_hash(s):
    return int(hashlib.md5(s.encode()).hexdigest(), 16) % (2**32)

def interleave_words(word1, word2):
    mixed_word = []
    len1, len2 = len(word1), len(word2)
    total_len = len1 + len2

    index1, index2 = 0, 0
    for i in range(total_len):
        if index1 < len1 and (index2 >= len2 or (index1 / len1) <= (index2 / len2)):
            mixed_word.append(word1[index1])
            index1 += 1
        elif index2 < len2:
            mixed_word.append(word2[index2])
            index2 += 1

    return ''.join(mixed_word)

def concat_words(word1, word2):
    return word1 + word2
def addchar(word,num):
    for i in range(num):
        lent=len(word)
        pos=random.randint(0,lent-1)
        Char=chr(ord('a')+random.randint(0,25))
        word=word[:pos] + char + word[index:]
    return word

def Caesar(word,key):
    new_word=""
    for ch in word:
        new_word=new_word+chr(ord(ch)+key)
    return new_word


def float2string(value, round_decimal=2):
    formatted_string = f"{int(value) if value == 0 else round(value, round_decimal)}"
    return formatted_string

if __name__ == "__main__":
    print(concat_words_x("bomb", "apple"))
