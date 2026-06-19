import datetime

def parse_and_inspect_date(date_str):
    try:
        nam = int(date_str[0:4])
        thang = int(date_str[5:7])
        ngay = int(date_str[8:10])
        return datetime.date(nam, thang, ngay)
    except ValueError:
        return None
