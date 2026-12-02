#Palindrome
def palindrome(n):
    n=abs(n)
    rev=0
    original=n
    while n>0:
        digit=n%10
        rev= rev *10 + digit
        n//=10
    if original == rev :
        print("True")
    else:
        print("False")
palindrome(131)