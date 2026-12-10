class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        ordered = sorted(products)

        return [
            [p for p in ordered if p.startswith(searchWord[: i + 1])][:3]
            for i in range(len(searchWord))
        ]
