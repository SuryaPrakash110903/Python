def wordFreq(sentence):
    freq={}
    seen=set()
    words=sentence.split()
    for word in words:
        if word not in seen:
            freq[word]=1
            seen.add(word)
        else:
            freq[word]+=1
    return freq
sentence="the cat and the hat"
frequency=wordFreq(sentence)
print("Count of words")
print(frequency)