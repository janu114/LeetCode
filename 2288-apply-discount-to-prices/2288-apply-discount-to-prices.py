class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        res = []
        for word in sentence.split():
            if word.startswith('$') and word[1:].isdigit():
                price = int(word[1:])
                price = price * (100 - discount) / 100
                word = '$' + format(price, '.2f')
            res.append(word)
        return ' '.join(res)