# Netflix-data-analysis
1. Project Overview

This project performs exploratory data analysis (EDA) on Netflix’s movie and TV show catalog.
It reveals insights about:

Content trends

Popular genres

Release patterns

Country-wise production

Ratings distribution

Movie vs TV show differences

2. Objective

Analyze the Netflix dataset to identify patterns in content production and provide key business insights through:

Data cleaning

EDA

Visualizations

Statistical summaries

3. Dataset

Name: netflix_titles.csv
Source: Kaggle Netflix Movies and TV Shows Dataset

Dataset contains:

show_id

type (Movie/TV Show)

title

director

cast

country

date_added

release_year

rating

duration

listed_in

description

4. Tech Stack

Python

Pandas

NumPy

Matplotlib

Seaborn

Jupyter Notebook

5. Project Workflow
A. Data Cleaning

Handle missing values

Standardize text

Extract numerical duration from "duration" column

Convert "date_added" to datetime

B. Exploratory Data Analysis

Movies vs TV shows distribution

Top genres

Top production countries

Trend of releases over time

Rating distribution

Duration analysis

C. Visualizations

Saved in the visuals/ folder:

Genre frequency plot

Country-wise production chart

Release year trend

Duration distribution

6. Key Insights

Movies form the majority (~70%) of the catalog.

India and the US are among the top producers after the USA.

Drama, International Movies, and Comedies are the most common genres.

Content production increased significantly after 2015.

Most movies lie in the 80–120 minute duration range.