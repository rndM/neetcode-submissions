class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:

        return [
            [p for p in sorted(products) if p.startswith(searchWord[:i + 1])][:3]
            for i in range(len(searchWord))
        ]
