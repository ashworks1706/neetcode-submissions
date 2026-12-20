from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        st = sorted(strs)
        st_s = ["".join(sorted(i)) for i in st ]
        
        index_map = defaultdict(list)

        for index, word in enumerate(st_s):
            index_map[word].append(index)
        res =[ ]

        for element in list(index_map.values()):
            res.append([ st[e] for e in element])
        
        return res