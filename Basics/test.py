def isPalindrome(s):
    curr=str(s).upper()
    reverse=""
    for char in curr:
        reverse= char + reverse
    if curr == reverse:
        print("It's a Palindrome")
    else:
        print("It's not a Palindrome")
isPalindrome("dodod")