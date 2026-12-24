class WordDictionary:

    def __init__(self):
        self.data=[]

    def addWord(self, word: str) -> None:
        self.data.append(word)

    def search(self, word: str) -> bool:
        for w in self.data:
            if len(w)!=len(word):
                continue
            i=0
            while i<len(word):
                if w[i]==word[i] or word[i]=='.':
                    i+=1
                else:
                    break
            if i==len(word):
                return True
        return False
