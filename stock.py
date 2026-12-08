stock_prices = [34.68, 36.09, 34.94, 33.97, 34.68, 35.82, 43.41, 44.29, 44.65, 53.56, 49.85, 48.71, 48.71, 49.94, 48.53, 47.03, 46.59, 48.62, 44.21, 47.21]

def price_at(index):
    return stock_prices[index - 1]
print(price_at(5))
def max_price(a, b):
  prices = [price_at(day) for day in range(a, b + 1)]
  return max(prices)
print(max_price(1,19))
def min_price(a, b):
  prices = [price_at(day) for day in range(a, b + 1)]
  return min(prices)
print(min_price(1, 7))
