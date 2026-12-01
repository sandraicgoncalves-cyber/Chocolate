# Data Cleaning with Pandas

## Project Overview
We are a guiding tour company looking to looking to lauch a new product with an app. 
One platform for every kind of ocean adventure, with responsible shark experiences and marine conservation at its heart.
But this exciting idea is only the beginning. We rely on data to help us discover where to launch, which experiences to offer and how to build a product that benefits both travelers and the ocean.

What data should we collect and analyse in order to check if this product is worth pursuing?

For this venture we focused firstly in data related with interactions with sharks. These incidents have a significant impact in all coastal tourism businesses ([source](https://bond.edu.au/thinking-steps/ideas-impact/shark-bites-are-on-rise-are-we-to-blame)).

For the data analysis in this project, we use Python and pandas to clean and analyze the Global Shark Attack dataset (GSAF5.csv). 

The goal is to prepare the data for exploratory analysis and investigate which coastal regions offer the strongest initial opportunities for responsible shark tourism.
 
 ## Technologies Used

- Python
- pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly Express Bar Chart
- Jupyter Notebook



## Research Question or Hypothesis
Where, when, why and under what circunstances shark encounters create a need for responsible tourism?
Hypothesis:
- Recorded shark incidents are geographically concentrated;
- The distribution of incidents across activities varies by outcome;
- Shark attacks are more frequent with certain activities.


## Dataset - Main columns, what they represent and cleaning process:
Column: Country
Meaning: Country of incident
Data type: String
Main problems: Inconsistent capitalization (e.g., mixed uppercase/lowercase) and trailing spaces; contained 50 missing values	
Action taken: Striped extra whitespace, converted strings to title case and replaced "NaN "values with "Unknown"

Column: Activity
Meaning: Victim activity during the incident	
Data type: String
Main problems: Varied casing, trailing whitespace, and unstandardized descriptions of activities
Action taken: Strip whitespace, convert text to lower case to normalize categories, and fill missing values with "Unknown"

Column: Fatal (Y/N)
Meaning: Whether incident was fatal	
Data type: String
Main problems: Ambiguous values (e.g. "F", "NQ" or "M", instead of "Y" or "N"), different spellings, incoerent values and blanks
Action taken: Map to consistent values

Column: Injury
Meaning: The injury that resulted from the incident
Data type: String
Main problems: Repeated patterns or variations: different severity words, multiple spellings or phrases, body parts following a repeated phrase
Action taken: Created an outcome column by grouping the free-text descriptions into consistent categories. 1st: normalized the text to avoid problems caused by capitalization and spacing; 2nd: defined categories using clear rules - ordered; 3rd: manually reviewed the ambiguous records

Column: Date
Meaning: Incident date
Data type: String
Main problems: Multiple formats and missing values
Action taken: Parse separately
		
Column: Age	
Meaning: Victim age	
Data type: String	
Main problems: Multiple formats (numerical age, age as decade and age categories) and missing values:high volume of missing values(2994 missing rows), numerical column with non-numeric text strings	
Action taken: Inspect top value counts, quantify missing values and check for non-numeric entries. After this we decided to change the ages to interval ages

Column: Year
Meaning: Year the incident occurred	
Data type: String	
Main problems: Mixed data types	
Action taken: Considered dates above 2000, converted to numeric


## General Cleaning Process

Main transformations performed:

- Handled missing values - inspected the missing values and changed to "Unknown" the remaining missing values on the columns and rows we kept. We concluded that a valid analysis could still be performed.
- Removed irrelevant columns and rows: columns and rows with most of the values "nan", vague column names. We would not be able to extract any relevant insight from this data.
- Checked duplicate records and did not find any
- Standardized text values: standardized descriptions, outcomes, inconsistencies in wording
- Converted strings in numerical columns to numeric values
- Converted dates into a consistent format
- Converted ages in grouped intervals 
- Created  new analytical collumns and transformed the existing analytical columns



## Exploratory Data Analysis

The raw dataset contains data from the years 1845 to 2026, historical and global shark-related incidents, dates, locations, water activities, injuries and fatality information. Contains structured, free-text and missing data from many fields. This data is distributed throughout 7125 rows and 257 columns.

We decided to analyse data from the year 2000 to 2025 to understand the last decades trends.


- Recorded Shark Incidents around the world
    - The map shows that recorded shark incidents are concentrated in certain countries, with darker blue areas representing higher numbers of recorded incidents. 

- Shark Incident Outcomes by Water Activity: 
    - Surfing has the highest total number of recorded incidents among the three activities and fishing has the fewest recorded incidents. Most incidents involve the "injury" or "no_injury" outcomes, while fatal incidents are a smaller portion of the total.
    - Swimming has more recorded fatal incidents relative to the other outcome categories
    
- Recorded Shark Incidents Over Time:
    - The chart shows that recorded incidents increased between 2010 and 2015, reached a peak around 2015, and then declined afterward.

- Comparison of fatal and nonfatal incidents - the data set has a much higher number of survivers of shark interactions than fatal victims. Most of the incidents resulted in an injury but the number of confirmed fatal or unknown outcomes is low.

## Main Findings

We analysed geography, activities, trends, outcomes, investigated incident paterns and data quality.
Our analysis aims to uncover how recorded shark incidents change over time, when they occur and how patterns vary across locations, activities and outcomes.
But the real opportunity lies in combining these insights with tourism demand, operator availability and customer behaviour.
By connecting these different data sources, we can move beyond describing historical patterns and begin answering a more valuable business question: Where can we build an ocean adventure platform that customers trust, operators value and marine conservation benefits from?
Our goal is not simply to find a place to launch. It is to identify a place where adventure and responsible ocean tourism can grow together.

Future analytics actions: perform a market research (tourist demand, conservation partners, competitors and checking commercial viability)

## Presentation url
https://docs.google.com/presentation/d/14jnxuM-5ms-RXkjNkz85TOj1pPprUeZ_fSxNi_KREp0/edit?usp=sharing



#Chocolate
# Chocolate
