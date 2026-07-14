import pandas as pd
demo_data = pd.read_csv("adult.data.csv")
print(demo_data.head())
race_count = demo_data["race"].value_counts()
print(race_count)
men =demo_data[demo_data["sex"]== "Male"]
avrg_age_men = men["age"].mean()
print(avrg_age_men)
percentage_bachelors =((demo_data["education"]=="Bachelors").sum()/len(demo_data))*100
print(round(percentage_bachelors))
higher_education = demo_data[demo_data["education"].isin(["Bachelors","Masters","Doctorate"])]
lower_education = demo_data[~demo_data["education"].isin(["Bachelors","Masters","Doctorate"])]
higher_education_rich = ((higher_education["salary"]==">50K").sum()/len(higher_education))*100
lower_education_rich = ((lower_education["salary"]==">50K").sum()/len(lower_education))*100
print("Higher education >50k:")
print(round(higher_education_rich))
print("Lower education >50k:")
print(round(lower_education_rich))
min_work_hours = demo_data["hours-per-week"].min()
print("\n5. Minimum work hours:")
print(min_work_hours)
num_min_workers = demo_data[demo_data["hours-per-week"] == min_work_hours]
rich_percentage = ((num_min_workers["salary"] == ">50K").sum()/ len(num_min_workers)) * 100
print("\nRich percentage among minimum-hour workers:")
print(round(rich_percentage))
country_percent = (demo_data[demo_data["salary"] == ">50K"]["native-country"].value_counts()/ demo_data["native-country"].value_counts()* 100)
highest_earning_country = country_percent.idxmax()
highest_earning_country_percentage = country_percent.max()
print("\n7. Highest earning country:")
print(highest_earning_country)
print(round(highest_earning_country_percentage, 1))
top_IN_occupation = (demo_data[(demo_data["native-country"] == "India")& (demo_data["salary"] == ">50K")]["occupation"].value_counts().idxmax())

print("\n8. Top occupation in India (>50K):")
print(top_IN_occupation)