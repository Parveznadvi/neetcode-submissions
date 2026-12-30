class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        lgcp = ""

        if(len(strs)==1):
            return strs[0]

        first = strs[0]
        for i in range(len(first)):
            for word in strs[1:]:
                # if i >= len(word):
                #     return lgcp
                if i < len(word) and first[i]==word[i]:
                    continue
                else:
                    return lgcp
            lgcp+=first[i]  

        return lgcp

        