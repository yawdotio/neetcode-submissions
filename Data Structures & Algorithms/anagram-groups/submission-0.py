class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = [] # This is a list that stores the results
        indexes = {} # Each new anagram is added as a key that will store its index in the results array

        # A counter will be used in this example to identify the anagrams

        for word in strs:
            word_count = {}
            
            for ch in word:
                word_count[ch] = word_count.get(ch, 0) + 1

            key = tuple(sorted(word_count.items()))
            if key in indexes:
                result[indexes[key]].append(word)
            else:
                result.append([word])
                indexes[key] = len(result) -1
            


        return result
        