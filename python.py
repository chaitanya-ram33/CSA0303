num = int(input("enter the number:"))
s = str(num)

if len(s) % 2 == 0:
    a = int(s[:len(s)//2])
    b = int(s[len(s)//2 :])

if ( a + b ) ** 2 == num :
    print("tech number")
else :
    print("not a tech number")
