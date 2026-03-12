import pandas as pd

def calculate_demographic_data(print_data=True):
    # Load the dataset
    df = pd.read_csv('adult.data.csv')

    # 1. How many people of each race are represented in this dataset?
    race_count = df['race'].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    # 4. What percentage of people with advanced education (Bachelors, Masters, Doctorate) make >50K?
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education_rich = df[higher_education]['salary'].value_counts(normalize=True).get('>50K', 0) * 100
    higher_education_rich = round(higher_education_rich, 1)

    # 5. What percentage of people without advanced education make >50K?
    lower_education = ~higher_education
    lower_education_rich = df[lower_education]['salary'].value_counts(normalize=True).get('>50K', 0) * 100
    lower_education_rich = round(lower_education_rich, 1)

    # 6. What is the minimum number of hours a person works per week?
    min_work_hours = df['hours-per-week'].min()

    # 7. What percentage of people who work the minimum number of hours per week have a salary of >50K?
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_min_workers = (num_min_workers['salary'] == '>50K').mean() * 100
    rich_min_workers = round(rich_min_workers, 1)

    # 8. What country has the highest percentage of people that earn >50K?
    country_salary = df.groupby('native-country')['salary'].value_counts(normalize=True).unstack().fillna(0)
    highest_earning_country = country_salary['>50K'].idxmax()
    highest_earning_country_percentage = round(country_salary['>50K'].max() * 100, 1)

    # 9. Identify the most popular occupation for those who earn >50K in India
    top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with higher education earning >50K:", higher_education_rich)
        print("Percentage without higher education earning >50K:", lower_education_rich)
        print("Min work hours per week:", min_work_hours)
        print("Percentage earning >50K among those who work minimum hours:", rich_min_workers)
        print("Country with highest percentage earning >50K:", highest_earning_country)
        print("Highest percentage of people earning >50K in country:", highest_earning_country_percentage)
        print("Top occupation in India for those earning >50K:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_min_workers,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }

# If running this script directly, calculate and print the results
if __name__ == '__main__':
    calculate_demographic_data()
