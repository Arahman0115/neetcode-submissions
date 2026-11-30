class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anas = defaultdict(list)

        for word in strs:
            sorted_word = ''.join(sorted(word))
            anas[sorted_word].append(word)
        return list(anas.values())

