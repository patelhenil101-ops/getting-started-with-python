def matching_words(words):
    ctr = 0
    list=[]
    for word in words:
        if len(word) > 1 and word[0]==word[-1]:
            ctr+=1
            list.append(word)
            print("List all the words with the same first and last letter\n", list)
            return ctr

count = matching_words(['abc', 'cfc','aba','1221', 'xyz'])
print("number of words withthe same first and last letter", count)
                  