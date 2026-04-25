# You are in charge of the cake for a child's birthday. It will have one candle for each year of their total age. They will only be able to blow out the tallest of the candles. Your task is to count how many candles are the tallest.

def birthdayCakeCandles(candles):
    # Write your code here
    tall = 0
    candles.sort(reverse=True)
    tallest = candles[0]
    
    for i in candles:
        if i == tallest:
            tall += 1
    return tall

def betterSolution(candles):
    tallest = max(candles)
    return candles.count(tallest)

print(birthdayCakeCandles([3, 2, 1, 3]))