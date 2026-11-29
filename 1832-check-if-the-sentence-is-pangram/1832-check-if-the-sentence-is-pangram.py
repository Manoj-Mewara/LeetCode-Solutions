class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        s1 = set(sentence)
        if len(s1) == 26:
            return True
        else:
            return False

        # or, return len(s1) == 26 for return it will gill True or False in approprite condition.