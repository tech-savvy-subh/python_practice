def isPalinfrome(s):
    supp=str(s).upper()
    reverse = ""
    for char in supp:
        reverse = char + reverse
        #1st iteration adds 0th index 1 to reverse-1
        #2nd iteration adds 1st index 4 to reverse-41
        #3rd iteration adds 2nd index 1 to reverse-141
        #4th iteration adds 3rd index 4 to reverse-4141
        #5th iteration adds 4th index 5 to reverse -14141
    if reverse == supp:
        return True
    else:
        return False
print(isPalinfrome(14141))
