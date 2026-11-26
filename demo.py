
from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("MyFirstSparkProject") \
    .master("local[*]") \
    .getOrCreate()

# Print Spark version
print("Spark Version:", spark.version)
#=============================(Write the code below )============================================================================================
# Create sample data
data = [
    (1, "Swapnil", 25000),
    (2, "Rahul", 30000),
    (3, "Amit", 35000)
]

columns = ["ID", "Name", "Salary"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

# Display data
df.show()

# Stop Spark
spark.stop()
