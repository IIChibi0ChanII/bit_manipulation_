def bit_count(n : int) -> int:
    if n == 0:
        return 0
    count = 0
    while n > 0:
        count+=1
        n>>=1
    return count
print(f"bit count of 5 is {bit_count(5)}")
print(f"bit count of 0 is {bit_count(0)}")
print(f"bit count of 100 is {bit_count(100)}")
print(f"bit count of 53 is {bit_count(53)}") 