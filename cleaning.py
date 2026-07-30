from pyspark.sql import SparkSession
from pyspark.ml.feature import Imputer 

# create the spark session

def get_spark_session() :
    spark = (
        SparkSession.builder
        .appName("CSV cleaning MVP pipeline") 
        .master ("local[*]")
        .getOrCreate()
    )
    
    return spark 


# read the uploaded csv file 

def read_csv_file(file_path) :
    spark = get_spark_session() 
    
    dataframe = spark.read.csv(
        file_path,
        header = True ,
        inferSchema = True 
    )
    
    return dataframe 


# count tatl null values 

def count_total_null_values (dataframe) :
    pandas_dataframe = dataframe.toPandas() 
    total_null_values = pandas_dataframe.isnull().sum().sum() 
    
    return total_null_values 


# find neumwric columns 

def get_neumeric_columns (dataframe) :
    # return a list containing only neumeric col names 
    
    neumeric_columns = []   # list
    
    for field in dataframe.schema.fields :
        datatype = field.dataType.typeName() 
        
        if datatype in ["integer", "double" , "float", "long" , "short" ,"short", "decimal"] :
            neumeric_columns.append(field.name) 
            
    return neumeric_columns 


# fill null values 

def fill_null_values (dataframe, strategy) :
    neumeric_columns = get_neumeric_columns(dataframe) 
    
    if len(neumeric_columns) == 0 :
        return dataframe 
    
    imputer = Imputer(
        inputCols = neumeric_columns ,
        outputCols = neumeric_columns 
    ) 
    
    imputer.setStrategy(strategy) 
    model = imputer.fit(dataframe) 
    cleaned_dataframe = model.transform(dataframe) 
    
    return cleaned_dataframe 


# convert spark df => pandas df 

def convert_to_pandas_df (dataframe) :
    
    pandas_dataframe = dataframe.toPandas() 
    return pandas_dataframe 