days_of_month = {
    "1": 31, "2": 28, "3": 31, "4": 30, "5": 31, "6": 30,
    "7": 31, "8": 31, "9": 30, "10": 31, "11": 30, "12": 31
}

"""
Sun == 1
Mon == 2
Tue == 3
Wed == 4
Thu == 5
Fri == 6
Sat == 7
"""


def main():
    day = check_first_day_of_1991()
    print("Ngày đầu tiên của 1991:", day)  # Kiểm tra kết quả

    cnt, a = solve(_year=1991, to_year=2001, _day=day)
    print("Số lần Chủ Nhật rơi vào mùng 1:", cnt)
    print("Ngày đầu tiên của 2001:", a)


def check_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def solve(_year, to_year, _day):
    cnt = 0
    year = _year
    month = 1
    day = _day

    while year < to_year:
        if month == 2:
            days_of_month["2"] = 29 if check_leap_year(year) else 28

        cnt_day = days_of_month[str(month)]
        print(day, month, year)
        for _ in range(cnt_day):
            if _ == 0 and day == 1:
                print(f"day la dau thang {day} {month} {year}")
                cnt += 1
            day += 1
            if day == 7:
                day = 0

        if month == 12:
            month = 1
            year += 1
        else:
            month += 1

    return cnt, day


def check_first_day_of_1991():
    year = 1990
    month = 1
    day = 2  # Ngày 1/1/1990 là Thứ Hai

    while year < 1991:
        if month == 2:
            days_of_month["2"] = 29 if check_leap_year(year) else 28

        cnt_day = days_of_month[str(month)]

        for _ in range(cnt_day):
            day += 1
            if day == 7:
                day = 0

        if month == 12:
            month = 1
            year += 1
        else:
            month += 1

    return day  # Thứ của ngày 1/1/1991


if __name__ == '__main__':
    main()
