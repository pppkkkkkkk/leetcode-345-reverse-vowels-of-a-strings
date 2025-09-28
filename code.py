class Solution:
    def reverseVowels(self, s: str) -> str:
        # replaceList = ["a","A","e","E","i","I","o","O","u","U"]
        # replaceSet = set(replaceList)

        # result = list(s)
        # i = 0
        # j = len(result)-1

        # print(result)
        # while j > i:
        #     while i<j and s[i] not in replaceSet:
        #         i +=1
        #     while j>i and s[j] not in replaceSet:
        #         j -=1
            
        #     if j>i:
        #         result[i], result[j] = result[j], result[i]
        #         i += 1
        #         j -= 1

        # return "".join(result)

        stack = []
        n = len(s)
        vowels = ["a","A","e","E","i","I","o","O","u","U"]
        # for i in range(n):
        #     if s[i] in vowels:
        #         stack.append(s[i])
        stack = [c for c in s if c in vowels]

        result = ""
        for i in range(n):
            if s[i] in vowels:
                result += stack.pop()
            else:
                result += s[i]
        
        return result