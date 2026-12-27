class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        card_counts = Counter(hand)
        for g in range(len(hand) // groupSize):
            min_card = min(k for k, v in card_counts.items() if v > 0)
            for i in range(groupSize):
                if card_counts[min_card + i] > 0:
                    card_counts[min_card + i] -= 1
                else:
                    return False
        return True
