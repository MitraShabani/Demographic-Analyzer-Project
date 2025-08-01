import pandas as pd
import matplotlib.pyplot as plt

def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('adult.data.csv')
    
    # race number 
    race_count = df['race'].value_counts()

    # the average age of men
    average_age_men = df[df['sex'] == 'Male']['age'].mean()
    
    # the percentage of people who have a Bachelor's degree
    percentage_bachelors = (df['education'] == 'Bachelors').sum() / len(df) * 100

    # percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K
    # percentage of people without advanced education make more than 50K

    # with and without `Bachelors`, `Masters`, or `Doctorate`
    higher_education = df['education'].isin(['Bachelors','Masters','Doctorate'])
    lower_education = ~df['education'].isin(['Bachelors','Masters','Doctorate'])
    
    # percentage with salary >50K
    higher_education_rich = (df[higher_education]['salary'] == '>50K').sum() / len(df[higher_education]) * 100
    lower_education_rich = (df[lower_education]['salary'] == '>50K').sum() / len(df[lower_education]) * 100
    
    
    # the minimum number of hours a person works per week (hours-per-week feature)
    min_work_hours = df['hours-per-week'].min()
    
    # percentage of the people who work the minimum number of hours per week have a salary of >50K
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = (num_min_workers['salary'] == '>50K').sum() / len(num_min_workers) * 100

    # country has the highest percentage of people that earn >50K
    highest_earning_country = (df[df['salary'] == '>50K']['native-country'].value_counts() / df['native-country'].value_counts() * 100).idxmax()
    highest_earning_country_percentage = (df[df['salary'] == '>50K']['native-country'].value_counts() / df['native-country'].value_counts() * 100).max()

    # the most popular occupation for those who earn >50K in India.
    top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].mode()[0]

    # Step 11: Visualize race count
    race_count.plot(kind='bar', color='skyblue')
    plt.title('Distribution of Races in Dataset')
    plt.xlabel('Race')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.savefig('race_distribution.png')
    plt.close()

    # Visualization 3: Scatterplot for age vs. hours-per-week by salary
    plt.figure(figsize=(10, 6))
    # Split data by salary
    high_salary = df[df['salary'] == '>50K']
    low_salary = df[df['salary'] == '<=50K']
    plt.scatter(low_salary['age'], low_salary['hours-per-week'], color='blue', alpha=0.5, label='<=50K', s=50)
    plt.scatter(high_salary['age'], high_salary['hours-per-week'], color='orange', alpha=0.5, label='>50K', s=50)
    plt.xlabel('Age')
    plt.ylabel('Hours per Week')
    plt.title('Age vs. Hours per Week by Salary')
    plt.legend()
    plt.tight_layout()
    plt.savefig('age_hours_salary_scatter.png')
    plt.close()


    # ***************************
    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
