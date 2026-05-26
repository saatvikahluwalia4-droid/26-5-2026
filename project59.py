def prints(n):
    if n <= 0:
        return
    print("1codingal")
    prints(n//2)
    prints(n//2)
prints(8)