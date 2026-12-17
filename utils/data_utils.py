def split_words(text,size=90,overlap=15):
    """
    Move forward by size-overlap. stop once the last word is covered
    """
    if not 0<=overlap<size:
        raise ValueError("require 0<=overlap<size")
    words =text.split()
    for start in range(0,len(words),size-overlap):
        yield " ".join*=(words[start:start+size])
        if start+size>=len(words):
            break