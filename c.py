from collections import Counter

# T = int(input().strip())
# for _ in range(T):
#     N = int(input().strip())
#     arr = list(map(int,input().strip().split()))
#     freq = Counter(arr)
#     arr.sort(key = lambda x: (-freq[x],x))
#     print("".join(map(str,arr)))

s= input().strip()
ascii_values = [ord(char) for char in s]
total_sum = sum(ascii_values)
# ascii_str = "+".join(map(str,ascii_values))
print(total_sum)