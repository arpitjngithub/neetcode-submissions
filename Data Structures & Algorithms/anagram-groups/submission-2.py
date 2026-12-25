class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans=[]

        for i in range(len(strs)):
            tmp=[0]*26
            for j in range(len(strs[i])):
                tmp[ord(strs[i][j])-ord('a')]+=1
            ans.append(tmp)

        d=defaultdict(list)
        for i in range(len(strs)):
            d[tuple(ans[i])].append(strs[i])
        
        return list(d.values())
        