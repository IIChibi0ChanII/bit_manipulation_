def odd_or_even(n:int) -> str:
    if n&1==1:
        return f"{n} is odd"
    else:
        return f"{n} is even"
print(odd_or_even(239578280347))
print(odd_or_even(430242375230))