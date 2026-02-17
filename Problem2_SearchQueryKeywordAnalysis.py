query = "Buy mobile phone buy phone online"

query = query.lower()

words = query.split()

count ={}

for word in words:
    if word in count:
        count[word] +=1
    else:
        count[word]=1

result = {}

for word in count:
    if count[word]>1:
        result[word] = count[word]

print(result)

