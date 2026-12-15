def initial(text):
    words = text.title().split()
    word_1 = words[0][0]
    word_2 = words[1][0]
    word_3 = words[2][0]
    return ".".join([word_1,word_2,word_3])

#print(initial("ravi kumar patel"))
assert initial("ravi kumar singh") == "R.K.S"
assert initial("jaya surya patel") == "J.S.P"   
