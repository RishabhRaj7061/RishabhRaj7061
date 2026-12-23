# LeetCode 121: Best Time to Buy and Sell Stock
# Track the minimum price so far: O(n) time, O(1) space.


def max_profit(prices):
    min_price = float('inf')
    best = 0
    for price in prices:
        min_price = min(min_price, price)
        best = max(best, price - min_price)
    return best


if __name__ == '__main__':
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    print('ok')
