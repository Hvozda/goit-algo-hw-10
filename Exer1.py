coins = [50,25,10,5,2,1]

def find_coins_greedy(amount, coins):
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result

def find_min_coins(amount, coins):
    # dp[i] will be storing the minimum number of coins
    dp =[0] + [float('inf')] * amount
    #last_coin[i] will store the last coin used to make amount i
    last_coin = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0 and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin

    if dp[amount] == float('inf'):
        return -1

    result = {}
    current = amount
    while current > 0:
        coin = last_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result

if __name__ == "__main__":
    amount = 113
    print("Greedy approach:", find_coins_greedy(amount, coins))
    print("Dynamic programming approach:", find_min_coins(amount, coins))

