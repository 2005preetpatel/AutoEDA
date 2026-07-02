import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from collections import Counter
import plotly.express as px
from streamlit_option_menu import option_menu
import data_analysis_functions as function
import data_preprocessing_function as preprocessing_function
import base64

def heatmap_highlight(df, cmap):
    return df.style.background_gradient(cmap=cmap)



st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="AutoEDA Analysis", layout="wide")


# ---------------- CSS ----------------
st.markdown("""
<style>

/* REMOVE TOP SPACE */ 
section.main > div {padding-top:0rem !important;} 
.block-container {padding-top:0rem !important;} 
header {visibility:hidden;} 

body {
    background:linear-gradient(135deg,#fdfbfb,#ebedee);
    font-family:Segoe UI;
}

/* NAVBAR */ 
.nav-link{
    color:black!important;
    text-decoration:none!important;
    font-size:200px;
    font-weight:600;
    margin-left:28px;
    transition:0.3s;
}

.nav-link:hover{
    color:black!important;
    transform:scale(1.20);
}

/* Top Nav */

.nav-wrapper{
    background:white;
    padding:25px;
    border-radius:20px;
    box-shadow:0 8px 25px rgba(0,0,0,.08);
    text-align:center;
    margin-bottom:40px;
}

.nav-btn{
    background:linear-gradient(135deg,#6366f1,#ec4899);
    color:white;
    padding:14px 35px;
    border-radius:18px;
    font-size:18px;
    margin:15px;
    display:inline-block;
}

/* Boxes */
.box{
    background:white;
    border-radius:22px;
    padding:25px;
    min-height:400px;
    box-shadow:0 10px 30px rgba(0,0,0,.08);
    transition:.3s;
    margin-left:50px;
    margin-right:50px;
}

.box:hover{
    transform:scale(1.02);
}

h3{
    color:#4f46e5;
    margin-bottom:15px;
}

li{
    margin-bottom:8px;
}

ul{
    padding-left:20px;
}
            
.stButton button{
    height:60px;
    width:100%;
    position:relative;
    top:-15px;  
}

</style>
""", unsafe_allow_html=True)


# ---------------- NAVBAR ----------------
c1,c2 = st.columns([6,1])

with c1:
    col_logo, col_text = st.columns([1,11])

    with col_logo:
        st.image("icon.png", width=60)

    with col_text:
        st.markdown("""
        <div style="display:flex;align-items:center;height:60px;">
            <h1 style="margin:0;padding:0;margin-left:-50px;">AutoEDA</h1>
        </div>
        """, unsafe_allow_html=True)

with c2:
    st.markdown('<div style="text-align:right;">', unsafe_allow_html=True)
    if st.button("🏠 Home"):
        st.switch_page("main.py")
    st.markdown('</div>', unsafe_allow_html=True)


# ---------------- GET DATA ----------------
if "df" not in st.session_state:
    st.warning("⚠ Please upload dataset from Home page")
    st.stop()

df = st.session_state.df


if "new_df" not in st.session_state:
    st.session_state.new_df = st.session_state.df.copy()

df = st.session_state.df
new_df = st.session_state.new_df

num_columns, cat_columns = function.categorical_numerical(df)


# ---------------- MENU ----------------
selected = option_menu(
    menu_title=None,
    options=['Content','Data Overview', 'Data Exploration', 'Data Preprocessing'],
    icons=['house-heart', 'folder', 'bar-chart-fill', 'hammer'],
    orientation='horizontal'
)


# ---------------- CONTENT ----------------
if selected=='Content':

    c1,c2,c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="box">
        <h3>📁 Dataset Overview</h3>
        <ul>
        <li>Dataset Preview</li>
        <li>Dataset Summary</li>
        <li>Missing Values</li>
        <li>Statistics & Visualization</li>
        <li>Data Types</li>
        <li>Column Search</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="box">
        <h3>📊 Data Exploration</h3>
        <ul>
        <li>Feature Distribution</li>
        <li>Numerical Analysis</li>
        <li>Distribution Plots</li>
        <li>Scatter Plot</li>
        <li>Categorical Analysis</li>
        <li>Feature Relationships</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="box">
        <h3>🛠 Data Preprocessing</h3>
        <ul>
        <li>Remove Columns</li>
        <li>Handle Missing Data</li>
        <li>Encode Categories</li>
        <li>Feature Scaling</li>
        <li>Outlier Detection</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)



# ---------------- DATA OVERVIEW ----------------
if selected=='Data Overview':

    num_columns, cat_columns = function.categorical_numerical(df)

    st.subheader("1. Dataset Preview")
    st.markdown("This section provides an overview of your dataset. You can select the number of rows to display and view the dataset's structure.")
    function.display_dataset_overview(df,cat_columns,num_columns)

    st.subheader("3. Missing Values")
    function.display_missing_values(df)

    st.subheader("4. Data Statistics and Visualization")
    function.display_statistics_visualization(df,cat_columns,num_columns)

    st.subheader("5. Data Types")
    function.display_data_types(df)

    st.subheader("Search for a specific column or datatype")
    function.search_column(df)




# ---------------- DATA EXPLORATION ----------------
if selected=='Data Exploration':

    function.display_individual_feature_distribution(df,num_columns)

    st.subheader("Scatter Plot")
    function.display_scatter_plot_of_two_numeric_features(df,num_columns)

    if len(cat_columns)!=0:
        st.subheader("Categorical Variable Analysis")
        function.categorical_variable_analysis(df,cat_columns)
    else:
        st.info("The dataset does not have any categorical columns")


    st.subheader("Feature Exploration of Numerical Variables")
    if len(num_columns)!=0:
        function.feature_exploration_numerical_variables(df,num_columns)

    else:
        st.warning("The dataset does not contain any numerical variables")

    # Create a bar graph to get relationship between categorical variable and numerical variable
    st.subheader("Categorical and Numerical Variable Analysis")
    if len(num_columns)!=0 and len(cat_columns)!=0:
        function.categorical_numerical_variable_analysis(df,cat_columns,num_columns)
                
    else:
        st.warning("The dataset does not have any numerical variables. Hence Cannot Perform Categorical and Numerical Variable Analysis")



# DATA PREPROCESSING  
if selected=='Data Preprocessing':
    # st.header("🛠️ Data Preprocessing")
    revert = st.button("Revert to Original Dataset",key="revert_button")

    if revert:
        st.session_state.new_df = df.copy()

    # REMOVING UNWANTED COLUMNS
    st.subheader("Remove Unwanted Columns")
    columns_to_remove = st.multiselect(label='Select Columns to Remove',options=st.session_state.new_df.columns)

    if st.button("Remove Selected Columns"):
        if columns_to_remove:
            st.session_state.new_df = preprocessing_function.remove_selected_columns(st.session_state.new_df,columns_to_remove)
            st.success("Selected Columns Removed Sucessfully")
                
    st.dataframe(st.session_state.new_df)
       

    # Handle missing values in the dataset
    st.subheader("Handle Missing Data")
    missing_count = st.session_state.new_df.isnull().sum()

    if missing_count.any():

        selected_missing_option = st.selectbox(
            "Select how to handle missing data:",
            ["Remove Rows in Selected Columns", "Fill Missing Data in Selected Columns (Numerical Only)"]
        )

        if selected_missing_option == "Remove Rows in Selected Columns":
            columns_to_remove_missing = st.multiselect("Select columns to remove rows with missing data", options=st.session_state.new_df.columns)
            if st.button("Remove Rows with Missing Data"):
                st.session_state.new_df = preprocessing_function.remove_rows_with_missing_data(st.session_state.new_df, columns_to_remove_missing)
                st.success("Rows with missing data removed successfully.")

        elif selected_missing_option == "Fill Missing Data in Selected Columns (Numerical Only)":
            numerical_columns_to_fill = st.multiselect("Select numerical columns to fill missing data", options=st.session_state.new_df.select_dtypes(include=['number']).columns)
            fill_method = st.selectbox("Select fill method:", ["mean", "median", "mode"])
            if st.button("Fill Missing Data"):
                if numerical_columns_to_fill:
                    st.session_state.new_df = preprocessing_function.fill_missing_data(st.session_state.new_df, numerical_columns_to_fill, fill_method)
                    st.success(f"Missing data in numerical columns filled with {fill_method} successfully.")

                else:
                    st.warning("Please select a column to fill in the missing data")

        function.display_missing_values(st.session_state.new_df)

    else:
        st.info("The dataset does not contain any missing values")

    encoding_tooltip = '''**One-Hot encoding** converts categories into binary values (0 or 1). It's like creating checkboxes for each category. This makes it possible for computers to work with categorical data.
    **Label encoding** assigns unique numbers to categories. It's like giving each category a name (e.g., Red, Green, Blue becomes 1, 2, 3). This helps computers understand and work with categories.
    '''
    st.subheader("Encode Categorical Data")

    new_df_categorical_columns = st.session_state.new_df.select_dtypes(include=['object']).columns

    if not new_df_categorical_columns.empty:
        select_categorical_columns = st.multiselect("Select Columns to perform encoding",new_df_categorical_columns)

        #choose the encoding method
        encoding_method = st.selectbox("Select Encoding Method:",['One Hot Encoding','Label Encoding'],help=encoding_tooltip)
    

        if st.button("Apply Encoding"):
            if encoding_method=="One Hot Encoding":
                st.session_state.new_df = preprocessing_function.one_hot_encode(st.session_state.new_df,select_categorical_columns)
                st.success("One-Hot Encoding Applied Sucessfully")

            if encoding_method=="Label Encoding":
                st.session_state.new_df = preprocessing_function.label_encode(st.session_state.new_df,select_categorical_columns)
                st.success("Label Encoding Applied Sucessfully")


        st.dataframe(st.session_state.new_df)
    else:
        st.info("The dataset does not contain any categorical columns")

    feature_scaling_tooltip='''**Standardization** scales your data to have a mean of 0 and a standard deviation of 1. It helps in comparing variables with different units. Think of it like making all values fit on the same measurement scale.
    **Min-Max scaling** transforms your data to fall between 0 and 1. It's like squeezing data into a specific range. This makes it easier to compare data points that vary widely.'''


    st.subheader("Feature Scaling")
    new_df_numerical_columns = st.session_state.new_df.select_dtypes(include=['number']).columns
    selected_columns = st.multiselect("Select Numerical Columns to Scale", new_df_numerical_columns)

    scaling_method = st.selectbox("Select Scaling Method:", ['Standardization', 'Min-Max Scaling'],help=feature_scaling_tooltip)

    if st.button("Apply Scaling"):
        if selected_columns:
            if scaling_method == "Standardization":
                st.session_state.new_df = preprocessing_function.standard_scale(st.session_state.new_df, selected_columns)
                st.success("Standardization Applied Successfully.")
            elif scaling_method == "Min-Max Scaling":
                st.session_state.new_df = preprocessing_function.min_max_scale(st.session_state.new_df, selected_columns)
                st.success("Min-Max Scaling Applied Successfully.")
        else:
            st.warning("Please select numerical columns to scale.")

    st.dataframe(st.session_state.new_df)

    st.subheader("Identify and Handle Outliers")

        
    # Select numeric column for handling outliers
        


    selected_numeric_column = st.selectbox("Select Numeric Column for Outlier Handling:", new_df_numerical_columns)
    st.write(selected_numeric_column)

        
    # Display outliers in a box plot
    fig, ax = plt.subplots()
    ax = sns.boxplot(data=st.session_state.new_df, x=selected_numeric_column)
    st.pyplot(fig)


    outliers = preprocessing_function.detect_outliers_zscore(st.session_state.new_df, selected_numeric_column)
    if outliers:
        st.warning("Detected Outliers:")
        st.write(outliers)
    else:
        st.info("No outliers detected using IQR.")


    # Choose handling method
    outlier_handling_method = st.selectbox("Select Outlier Handling Method:", ["Remove Outliers", "Transform Outliers"])

    # Perform outlier handling based on the method chosen
    if st.button("Apply Outlier Handling"):
        if outlier_handling_method == "Remove Outliers":
               
            st.session_state.new_df = preprocessing_function.remove_outliers(st.session_state.new_df, selected_numeric_column,outliers)
            st.success("Outliers removed successfully.")

        elif outlier_handling_method == "Transform Outliers":
            # Provide options for transforming outliers (e.g., capping, log transformation)
            # Update st.session_state.new_df after transforming outliers
            st.session_state.new_df = preprocessing_function.transform_outliers(st.session_state.new_df, selected_numeric_column,outliers)
            st.success("Outliers transformed successfully.")
              
      
      # Show the updated dataset
    
    st.dataframe(st.session_state.new_df)
    

    if st.session_state.new_df is not None:
        # Convert the DataFrame to CSV
        csv = st.session_state.new_df.to_csv(index=False)
        # Encode as base64
        b64 = base64.b64encode(csv.encode()).decode()
        # Create a download link
        href = f'data:file/csv;base64,{b64}'
        # Display a download button
        st.markdown(f'<a href="{href}" download="preprocessed_data.csv"><button>Download Preprocessed Data</button></a>', unsafe_allow_html=True)
    else:
        st.warning("No preprocessed data available to download.")