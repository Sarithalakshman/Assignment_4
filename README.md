Swiggy's Restaurant Recommendation System using Streamlit
🍽️ Project Overview
This project involves building a restaurant recommendation system using real-world data, leveraging clustering or similarity measures for generating personalized suggestions, and showcasing the final product through an interactive web application built with Streamlit.
The system is designed to help users easily discover restaurants based on their specific preferences, enhancing their overall decision-making experience.


❓ Problem Statement:-
The primary objective is to develop a recommendation system using provided restaurant data that can recommend suitable dining options to users. Recommendations are generated based on user input features such as city, rating, cost, and cuisine preferences.

✨ Key Features & Business Use Cases:-
1.Personalized Recommendations: Helps users discover new restaurants based on their individual tastes and criteria.
2.Improved Customer Experience: Provides tailored suggestions to enhance user decision-making.
3.Interactive Interface: A user-friendly Streamlit application allows for easy input and clear display of recommendations.
4.Market Insights: The underlying model can offer insights into customer preferences and behaviors.
🚀 Approach and Methodology

The project follows a structured data science pipeline:
1. Data Understanding and Cleaning
Initial data handling, including identifying and dropping duplicate rows.
Managing missing values by imputing or dropping rows.
Saving the final clean data to cleaned_data.csv.

2. Data Preprocessing
Applying One-Hot Encoding to categorical features like 'name', 'city', and 'cuisine'.
Saving the trained One-Hot Encoder as a Pickle file (encoder.pkl) for use in the Streamlit application.
Creating a preprocessed, fully numerical dataset saved as encoded_data.csv.

3. Recommendation Methodology
The system uses K-Means Clustering or Cosine Similarity on the encoded dataset to identify similar restaurants.
Result Mapping: The indices from the recommendation results are mapped back to the original non-encoded data in cleaned_data.csv for human-readable output.

4. Streamlit Application
The application provides a user-friendly interface for accepting user preferences (e.g., city, cuisine, rating, price).
It processes the input, queries the recommendation engine, and displays the recommended restaurants using the clean data.

Project Deliverables
Source Code: Python scripts or notebooks with clear documentation.
Report: A comprehensive report summarizing the approach, data analysis, key results, and insights.
Data Files: cleaned_data.csv, encoded_data.csv, and encoder.pkl.
