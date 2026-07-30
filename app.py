import streamlit as st 
import tempfile 
import os 

from cleaning import (
    read_csv_file,
    count_total_null_values,
    fill_null_values,
    convert_to_pandas_df
)

# page configuration 
st.set_page_config(
    page_title = "MVP_pipeline_for csv file" ,
    page_icon = "📃" ,
    layout = "centered" 
)

# title 
st.title("MVP_pipeline_for csv file") 

st.write(
    "Upload a CSV file & clean missing values using " 
    "**Mean** or **Median** , and download the cleaned file ."
)

st.divider() 


# upload the csv file 
uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type = ["csv"]
)

# we will continue only if the user uplaod any csv file 
if uploaded_file is not None :
    
    # save uploaded file temporarily 
    with tempfile.NamedTemporaryFile(delete= False , suffix= ".csv" ) as temporary_file :
        temporary_file.write(uploaded_file.getvalue()) 
        temporary_file.flush()
        temporary_file_path = temporary_file.name 
        
        
    # read the csv using spark 
    spark_dataframe = read_csv_file(temporary_file_path) 
    
    print("Rows :", spark_dataframe.count())
    print("Columns :", spark_dataframe.columns)
    
    #show original data 
    st.subheader("original Dataset ") 
    original_pandas_df = convert_to_pandas_df(spark_dataframe) 
    
    st.dataframe (
        original_pandas_df,
        use_container_width = True 
    )
    
    # show total null values 
    total_null_values = count_total_null_values(spark_dataframe)
    
    st.write(
        f" ** Total Null values : ** {total_null_values} "
    )
    st.divider() 
    
    
    # user choose a strategy in b/w mean / median 
    strategy = st.radio(
        "Choose method to fill NULL value spaces : " ,
        options = ["mean", "median"] 
    )
    
    
    
    # run button 
    if st.button("Clean Daatset") :
        cleaned_spark_dataframe = fill_null_values(spark_dataframe, strategy) 
        cleaned_pandas_dataframe = convert_to_pandas_df(cleaned_spark_dataframe) 
        
        st.success("Daatset Cleaned successfully ! ") 
        
        st.subheader("Cleaned daatset") 
        
        st.dataframe (cleaned_pandas_dataframe , use_container_width = True) 
        
        remaining_nulls = count_total_null_values(cleaned_spark_dataframe) 
        
        st.write(
            f" ** Remaining Null values : ** {remaining_nulls} "
        )
        
        csv_file = cleaned_pandas_dataframe.to_csv(
            index=False 
        ).encode("utf-8") 
        
        
        #download button 
        st.download_button (
            label = "Download cleaned csv",
            data = csv_file ,
            file_name = "cleaned_dataset.csv" ,
            mime = "text/csv"
        )
        
        
    # Delete temporry file 
    if os.path.exists(temporary_file_path) :
        os.remove(temporary_file_path)