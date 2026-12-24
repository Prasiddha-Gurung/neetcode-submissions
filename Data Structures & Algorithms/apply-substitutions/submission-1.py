class Solution:
    def applySubstitutions(self, replacements: List[List[str]], text: str) -> str:

        keys = defaultdict(str)

        for i in replacements:
            keys[i[0]] = i[1]
        
        print(keys)
        formattedstr = text
        i =1
        while i < len(formattedstr) -1:
            if formattedstr[i-1] == '%' and formattedstr[i+1] == '%':
                formattedstr = formattedstr.replace(formattedstr[i-1: i+2], keys[formattedstr[i]])
            else:
                i+=1
            
        
        
        return formattedstr