employees = [("刘洋", "技术部", 92),("陈晨", "市场部", 88),
            ("吴迪", "技术部", 95),("林芳", "人事部", 85),
            ("郑浩", "市场部", 90),("周婷", "技术部", 89)]
sum_tech = 0
sum_market = 0
sum_hr = 0
count_tech = 0
count_market = 0
count_hr = 0
d = {}
def avg(x,y):
    res = x / y
    return res
for employee in employees:
    if employee[1] == '技术部':
        count_tech += 1
        sum_tech += employee[2]
    elif employee[1] == '市场部':
        count_market += 1
        sum_market += employee[2]
    else:
        count_hr += 1
        sum_hr += employee[2]
avg_tech = avg(sum_tech,count_tech)
avg_market = avg(sum_market,count_market)
avg_hr = avg(sum_hr,count_hr)
d['技术部'] = avg_tech
d['市场部'] = avg_market
d['人事部'] = avg_hr
rank = sorted(employees,key=lambda x:x[2],reverse=True)
print(f"部门平均分：{d}")
print(rank)










