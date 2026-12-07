class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        Hash = {}

        for val in strs:
            a = tuple(sorted(val))

            if a in Hash:
                Hash[a].append(val)
            else:
                Hash[a] = [val]

        return list(Hash.values())