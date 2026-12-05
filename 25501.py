for i in range(int(input())):
    a = 0

    def recursion(s, l, r):
        global a
        a += 1
        if l >= r: return 1
        elif s[l] != s[r]: return 0
        else: return recursion(s, l+1, r-1)

    def is_palindrome(s):
        return recursion(s, 0, len(s)-1)

    print(is_palindrome(input()), a)