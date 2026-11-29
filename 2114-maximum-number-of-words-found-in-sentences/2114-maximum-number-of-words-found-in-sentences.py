class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        s1 = set()
        for i in sentences:
            counting = i.count(" ")
            count = counting + 1    # The white space & + 1 is the total no. of word.
            s1.add(count)
        return max(s1)

        # we can't directly give max(count). because python gives the error, int object is not iterable. so, we can use set. & find the max(set/s1).
        
                

            