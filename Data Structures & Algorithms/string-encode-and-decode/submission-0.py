class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            #append the length of a word to the encoded string with a # after it, then each word is added
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        #i is a pointer that helps count the number of characters in a word
        res, i = [], 0

        #while i is in bounds of the length of the string
        while i < len(s):
            j=i
            #while j is not at a # move forward to get the length of the next word
            while s[j] != "#":
                j+= 1
            #tells how many character we have to read after #, go from i (where the word starts) to j (where the word ends)
            length = int(s[i:j])
            #j goes past the # then the full length of the word
            res.append(s[j + 1 : j + 1 + length])
            #i is then put at the number of the next word, then resetting j and starting it at the next word as well
            i = j + 1 + length
        return res
