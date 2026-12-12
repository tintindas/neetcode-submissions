class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            k = str(sorted(word.lower()))
            if k not in groups:
                groups[k] = []
            groups[k].append(word)

        return list(groups.values())