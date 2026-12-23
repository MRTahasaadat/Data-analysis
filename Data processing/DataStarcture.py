# # پیدا کردن بهترین ، کمتریت و جمع فروش و میانگین فروش 

# months = [
#     "Farvardin",
#     "Ordibehesht",
#     "Khordad",
#     "Tir",
#     "Mordad",
#     "Shahrivar"
# ]

# sales = [
#     105000000,
#     110000000,
#     118000000,
#     125450000,
#     148750000,
#     162300000
# ]

# highest_sales = max(sales)
# low_sales = min(sales)

# highest_index = sales.index(highest_sales)
# low_index = sales.index(low_sales)

# best_month = months[highest_index]
# low_month = months[low_index]

# print(f"Best Month: {best_month}")
# print(f"Low Month: {low_month}")

# print(f"Highest Sales: {highest_sales:,}")
# print(f"Low Sales: {low_sales:,}")



# # =====================================
# # 1. Raw Data
# # =====================================

# symbol = "فملی"

# months = [
#     "Farvardin",
#     "Ordibehesht",
#     "Khordad",
#     "Tir",
#     "Mordad",
#     "Shahrivar"
# ]

# sales = [
#     105000000,
#     110000000,
#     118000000,
#     125450000,
#     148750000,
#     162300000
# ]


# # =====================================
# # 2. Descriptive Statistics
# # =====================================

# number_of_months = len(months)

# total_sales = sum(sales)

# average_sales = total_sales / number_of_months

# # =====================================
# # 3. Best and Worst Months
# # =====================================

# highest_sales = max(sales)
# highest_index = sales.index(highest_sales)
# best_month = months[highest_index]

# lowest_sales = min(sales)
# lowest_index = sales.index(lowest_sales)
# worst_month = months[lowest_index]

# # =====================================
# # 4. Monthly Growth
# # =====================================

# latest_sales = sales[-1]
# previous_sales = sales[-2]

# monthly_growth = (latest_sales - previous_sales) / previous_sales


# # =====================================
# # 5. Recent Performance
# # =====================================

# recent_sales = sales[-3:]
# recent_total = sum(recent_sales)
# recent_average = recent_total / len(recent_sales)

# # =====================================
# # 6. Historical Comparison
# # =====================================

# historical_sales = sales[:-1]

# historical_average = sum(historical_sales) / len(historical_sales)

# growth_vs_average = (latest_sales - historical_average) / historical_average


# # =====================================
# # 7. Reporting
# # =====================================

# print("=" * 45)
# print(f"Symbol: {symbol}")
# print("Unit: Million Rial")
# print("=" * 45)

# print(f"Number of Months: {number_of_months}")
# print(f"Total Sales: {total_sales:,}")
# print(f"Average Sales: {average_sales:,.0f}")

# print("-" * 45)

# print(f"Best Month: {best_month}")
# print(f"Highest Sales: {highest_sales:,}")

# print(f"Worst Month: {worst_month}")
# print(f"Lowest Sales: {lowest_sales:,}")

# print("-" * 45)

# print(f"Monthly Growth: {monthly_growth:.2%}")
# print(f"Last 3 Months Sales: {recent_total:,}")
# print(f"Last 3 Months Average: {recent_average:,.0f}")

# print("-" * 45)

# print(f"Historical Average: {historical_average:,.0f}")
# print(f"Growth vs Average: {growth_vs_average:.2%}")

# print("=" * 45)


# ==========================================================================

# # =====================================
# # 1. Raw Data
# # =====================================

# symbol = "فولاد"

# months = [
#     "Farvardin",
#     "Ordibehesht",
#     "Khordad",
#     "Tir",
#     "Mordad",
#     "Shahrivar",
#     "Mehr",
#     "Aban",
#     "Azar"
# ]

# sales = [
#     210000000,
#     185000000,
#     240000000,
#     225000000,
#     198000000,
#     265000000,
#     280000000,
#     245000000,
#     310000000
# ]

# # # =====================================
# # # 2. Descriptive Statistics
# # # =====================================


# month_count = len(months)

# total_sales = sum(sales)

# average_monthly_sales = total_sales / month_count

# max_monthly_sales = max(sales)
# min_monthly_sales = min(sales)

# best_month_name = months[sales.index(max_monthly_sales)]
# worst_month_name = months[sales.index(min_monthly_sales)]

# monthly_sales_range = max_monthly_sales - min_monthly_sales

# # =====================================
# # 3. Quarterly Analysis
# # =====================================

# # برای اسلایس کردن هر فصل راه پایه این است که به شکل زیر عمل کنیم

# spring_monthly_sales = sales[:3]
# summer_monthly_sales = sales[3:6]
# autumn_monthly_sales = sales[6:9]


# spring_total_sales = sum(spring_monthly_sales )
# summer_total_sales = sum(summer_monthly_sales )
# autumn_total_sales = sum(autumn_monthly_sales )

# spring_average_monthly_sales = spring_total_sales / 3
# summer_average_monthly_sales = summer_total_sales / 3
# autumn_average_monthly_sales = autumn_total_sales / 3


# sales_growth_rate_spring_to_summer = (summer_average_monthly_sales - spring_average_monthly_sales) / spring_average_monthly_sales

# sales_growth_rate_summer_to_autumn = (autumn_average_monthly_sales - summer_average_monthly_sales ) / summer_average_monthly_sales


# # =====================================
# # 4. Trend Analysis
# # =====================================

# last_month_sales_growth_vs_previous_month = (sales[-1] - sales[-2]) / sales[-2]
# last_month_sales_growth_vs_first_month = (sales[-1] - sales[0]) / sales[0]

# monthly_sales_excluding_last = sales[:-1]
# average_monthly_sales_excluding_last = sum(monthly_sales_excluding_last) / len(monthly_sales_excluding_last)

# last_month_sales_pct_diff_vs_prior_average = (sales[-1] - average_monthly_sales_excluding_last) / average_monthly_sales_excluding_last
# average_sales_last_three_months = sum(sales[-3:]) / 3



# # =====================================
# # 4. Data Management
# # =====================================

# new_month = "Dey"
# new_sales = 295000000

# new_list_months = months.copy()
# new_list_sales = sales.copy()

# new_list_months.append(new_month)
# new_list_sales.append(new_sales)


# average_monthly_sales_new = sum(new_list_sales) / len(new_list_sales)

# sales_growth_rate_azar_to_dey = (new_list_sales[9] - new_list_sales[8]) 
# # sales_growth_rate_azar_to_dey = ((new_list_sales[-1] - new_list_sales[-2]) / new_list_sales[-2])
# # چون اسم ماه رو گفتی من مدل اولی نوشتم 

# updated_monthly_sales_descending = sorted(new_list_sales, reverse=True)


# # # =====================================
# # # 7. Reporting
# # # =====================================


# print("\n=== بخش A — آمار توصیفی ===")
# print(f"تعداد ماه‌های موجود: {month_count}")
# print(f"مجموع فروش: {total_sales:,}")
# print(f"میانگین فروش ماهانه: {average_monthly_sales:,.2f}")
# print(f"بیشترین مبلغ فروش: {max_monthly_sales:,}")
# print(f"کمترین مبلغ فروش: {min_monthly_sales:,}")
# print(f"نام بهترین ماه فروش: {best_month_name}")
# print(f"نام ضعیف‌ترین ماه فروش: {worst_month_name}")
# print(f"اختلاف بیشترین و کمترین مبلغ فروش: {monthly_sales_range:,}")

# print("\n=== بخش B — تحلیل فصلی ===")
# print(f"فروش ماه‌های بهار: {spring_monthly_sales}")
# print(f"مجموع فروش بهار: {spring_total_sales:,}")
# print(f"میانگین فروش ماهانهٔ بهار: {spring_average_monthly_sales:,.2f}")

# print(f"\nفروش ماه‌های تابستان: {summer_monthly_sales}")
# print(f"مجموع فروش تابستان: {summer_total_sales:,}")
# print(f"میانگین فروش ماهانهٔ تابستان: {summer_average_monthly_sales:,.2f}")

# print(f"\nفروش ماه‌های پاییز: {autumn_monthly_sales}")
# print(f"مجموع فروش پاییز: {autumn_total_sales:,}")
# print(f"میانگین فروش ماهانهٔ پاییز: {autumn_average_monthly_sales:,.2f}")

# print(f"\nنرخ رشد تابستان نسبت به بهار: {sales_growth_rate_spring_to_summer:.2%}")
# print(f"نرخ رشد پاییز نسبت به تابستان: {sales_growth_rate_summer_to_autumn:.2%}")

# print("\n=== بخش C — تحلیل روند فروش ===")
# print(
#     f"نرخ رشد {months[-1]} نسبت به {months[-2]}: "
#     f"{last_month_sales_growth_vs_previous_month:.2%}"
# )
# print(
#     f"نرخ رشد {months[-1]} نسبت به {months[0]}: "
#     f"{last_month_sales_growth_vs_first_month:.2%}"
# )
# print(f"میانگین فروش به‌جز ماه آخر: {average_monthly_sales_excluding_last:,.2f}")
# print(
#     f"درصد اختلاف فروش ماه آخر با میانگین ماه‌های قبل: "
#     f"{last_month_sales_pct_diff_vs_prior_average:.2%}"
# )
# print(f"میانگین فروش سه ماه اخیر: {average_sales_last_three_months:,.2f}")

# print("\n=== بخش D — مدیریت داده‌ها ===")
# print(f"ماه‌های اولیه: {months}")
# print(f"فروش‌های اولیه: {sales}")
# print(f"ماه اضافه‌شده: {new_month} | مبلغ فروش: {new_sales:,}")
# print(f"ماه‌های به‌روزشده: {new_list_months}")
# print(f"فروش‌های به‌روزشده به ترتیب زمانی: {new_list_sales}")
# print(f"میانگین جدید فروش ماهانه: {average_monthly_sales_new:,.2f}")
# print(f"نرخ رشد دی نسبت به آذر: {sales_growth_rate_azar_to_dey:.2%}")
# print(f"فروش‌های به‌روزشده به ترتیب نزولی: {updated_monthly_sales_descending}")



# months = [
#     "Farvardin",
#     "Ordibehesht",
#     "Khordad",
#     "Tir",
#     "Mordad"
# ]

# sales = [
#     150000000,
#     210000000,
#     180000000,
#     250000000,
#     200000000
# ]

# sales.sort()

# latest_sales = sales[-1]

# previous_sales = sales[-2]

# growth = (
#     (latest_sales - previous_sales)
#     / previous_sales
# )

# best_month = months[sales.index(max(sales))]

# print(f"Monthly Growth: {growth:.2%}")
# print(f"Best Month: {best_month}")
