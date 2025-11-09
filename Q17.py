
HUNDRED_AND = 10
DIC_NUM = {
    1: 3, 2: 3, 3: 5, 4: 4, 5: 4, 6: 3, 7: 5, 8: 5, 9: 4, 10: 3, 11: 6, 12: 6,
    13: 8, 14: 8, 15: 7, 16: 7, 17: 9, 18: 8, 19: 8, 20: 6, 30: 6, 40: 5, 50: 5,
    60: 5, 70: 7, 80: 6, 90: 6, 100: 7, 200: 10, 300: 12, 400: 11, 500: 11,
    600: 10, 700: 12, 800: 12, 900: 11, 1000: 14, 0:0 }
count = 0

def ten_digital_count(n):
    tmp = 0
    global count
    if n in DIC_NUM:
        count += DIC_NUM[n]
    else:
        tmp = n % 10
        count += DIC_NUM[tmp]
        count += DIC_NUM[n - tmp]

def hundreds_count(n):
    tmp = 0
    global count
    if n in DIC_NUM:
        count += DIC_NUM[n]
    else:
        tmp = n // 100
        count += DIC_NUM[tmp]
        count += HUNDRED_AND
        ten_digital_count(n % 100)

if __name__ == '__main__':
    print(count)
    for i in range(1,1001):
        if i < 100:
            ten_digital_count(i)
        else:
            hundreds_count(i)
    print(count)