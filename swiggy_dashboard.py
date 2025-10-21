#Import libraries
import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.metrics.pairwise import cosine_similarity

# Use Streamlit's caching feature to load these heavy files only once
@st.cache_data
def load_data_and_model():
    """Loads all saved files and performs final data cleaning."""
    try:
        # Load data files
        cleaned_df = pd.read_csv("cleaned_data.csv")
        encoded_df = pd.read_csv("encoded_data.csv")
        
        # Load the saved Encoder model
        with open('encoder.pkl', 'rb') as file:
            preprocessor = pickle.load(file)
            
        cleaned_df['name'].fillna('', inplace=True) 
        cleaned_df['name'] = cleaned_df['name'].astype(str)
            
        #Resolves NaN Errors
        encoded_df.fillna(0, inplace=True) 
        encoded_df = encoded_df.astype(float)
        
        #DO NOT compute the full cosine_sim matrix here to save 164 GiB of RAM.
        
        return cleaned_df, encoded_df, preprocessor
        
    except FileNotFoundError:
        st.error("Error: Required data files not found. Please ensure all files are in the same directory.")
        st.stop()
        
# Load into the app
df_cleaned, df_encoded, preprocessor = load_data_and_model()


@st.cache_data
def get_recommendations_by_name(restaurant_name, encoded_data, cleaned_data, count=5):

    
    if restaurant_name not in cleaned_data['name'].values:
        return pd.DataFrame()
        
    # 1. Get the row index of the chosen restaurant
    idx = cleaned_data[cleaned_data['name'] == restaurant_name].index[0]
    
    # 2. Extract the chosen restaurant's numerical features (vector)
    restaurant_vector = encoded_data.iloc[idx].values.reshape(1, -1)

    # 3.Compare the single restaurant vector 
    sim_scores = cosine_similarity(restaurant_vector, encoded_data.values)[0]
    
    # 4. Sort the scores from highest to lowest
    top_indices = np.argsort(sim_scores)[::-1]
    
    # 5. Get the indices of the top results (skipping the first one, which is itself)
    top_indices = top_indices[1:count + 1]
    
    # 6. Return the final, human-readable details
    return cleaned_data.iloc[top_indices]


st.title("🍽️ Swiggy Restaurant Recommendation System")
st.markdown("---")

#Recommend based on an existing restaurant
st.header("1. Recommend Based on a Favorite Restaurant")

# Create the dropdown menu using the 'name' column
restaurant_list = sorted(df_cleaned['name'].unique())
selected_restaurant = st.selectbox(
    "Choose a restaurant you already like:",
    restaurant_list
)

# Button to trigger the recommendation
if st.button("Generate Recommendations"):
    with st.spinner('Finding similar restaurants... (This can take a few seconds)'):
        # Call the core recommendation function
        recommendations = get_recommendations_by_name(selected_restaurant, df_encoded, df_cleaned, count=5)
        
        if not recommendations.empty:
            st.success(f"Top 5 Recommendations for **{selected_restaurant}**:")
            # Display the results in a clean table
            st.dataframe(
                recommendations[['name', 'city', 'cuisine', 'rating', 'cost']], 
                hide_index=True
            )
        else:
            st.warning("Could not find recommendations for this selection.")

st.markdown("---")

#Placeholder for the Advanced Feature
st.header("2. Recommend Based on Features")
st.caption("This advanced feature requires complex real-time encoding and is skipped for simplicity.")