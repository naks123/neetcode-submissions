class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hashmap1 = {}
        hashmap2 = {}

        for character in s: 
            if character in hashmap1: 
                hashmap1[character] += 1
            else:
                hashmap1[character] = 1
        for character in t:
            if character in hashmap2: 
                hashmap2[character] += 1
            else:
                hashmap2[character] = 1
        if hashmap1 == hashmap2:
            return True
        return False