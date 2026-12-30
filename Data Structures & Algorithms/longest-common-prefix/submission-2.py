class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        lgcp = ""

        if(len(strs)==1):
            return strs[0]

        flag = True
        first = strs[0]
        for i in range(len(first)):
            for word in strs[1:]:
                if i >= len(word):
                    flag=False
                    return lgcp
                if flag==True and first[i]==word[i]:
                    continue
                else:
                    flag=False
                    return lgcp
            if flag==True:
                lgcp+=first[i]  

        return lgcp

        