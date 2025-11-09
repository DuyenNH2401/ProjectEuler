days_of_month = {"1":31,"2":28, "3":31, "4":30, "5":31,"6":30, "7":31, "8":31, "9":30, "10":31, "11":30, "12":31}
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
    print(day)
    cnt, a = solve(_year=1901,to_year=2001,_day=day)
    print(cnt, a)

def check_leap_year(year):
    if year % 4 == 0 and year % 100 != 0:
        return True
    elif year % 400 == 0:
        return True
    else: return False

def solve(_year, to_year, _day):
    cnt = 0
    year = _year
    month = 1
    cnt_day = days_of_month[str(month)]
    day = _day

    while year != to_year:
        if month == 2 and check_leap_year(year):
            days_of_month["2"] = 29
        else:
            days_of_month["2"] = 28

        cnt_day = days_of_month[str(month)]
        if day == 0:
            cnt += 1

        for i in range(cnt_day):
            day += 1
            if day == 7: day = 0
        else:
            if month == 12:
                month = 1
                year += 1
            else:
                month += 1
    return cnt, day

def check_first_day_of_1991():
    year = 1900
    month = 1
    cnt_day = days_of_month[str(month)]
    day = 2
    while year < 1901:
        if month == 2:
            if check_leap_year(year):
                days_of_month["2"] = 29
            else: days_of_month["2"] = 28

        cnt_day = days_of_month[str(month)]
        for _ in range(cnt_day):
            day+=1
            if day == 7: day = 0
        else:
            if month == 12:
                month = 1
                year += 1
            else: month += 1
    return day

if __name__ == '__main__':
    main()