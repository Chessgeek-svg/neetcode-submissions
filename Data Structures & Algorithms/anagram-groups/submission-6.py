class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for word in strs:
            buckets = [0] * 26
            for char in word:
                c = ord(char) - ord('a')
                buckets[c] += 1
            counts = tuple(buckets)
            anagrams[counts].append(word)
        return list(anagrams.values())