def perfect_num(n):
    n=abs(n)
    if n <1:
        return False
    div_sum=1
    i=2
    while i*i <=n:
        pair=n // i
        if n % i == 0:
            div_sum+=i
            if i !=pair:
                div_sum+=pair
        i+=1
    return div_sum==n
print(perfect_num(6))

# 6--> 1+2+3
# 28--> 1+2+4+7+14
sum_divisors=1
