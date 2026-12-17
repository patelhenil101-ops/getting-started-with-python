class pair_element:
    def Twosums(self, nums, target):
        lookup={}

        for i, nums in enumerate(nums):
         if target-nums in lookup:
            return(lookup[target-nums], i)
         lookup[nums]=i

value=int(input("Enter sum for which you want to make this search:")) 
print("index1=%d, index2=%d" % pair_element.Twosums((10, 20, 30, 40, 50, 60, 70), value))   
