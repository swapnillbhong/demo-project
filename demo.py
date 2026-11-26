
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("M4_Spark_Test") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print(" ")

##################### start your code from below this line ##############################

data = [
    (1, "Swapnil", "Data Engineer"),
    (2, "Rahul", "Developer"),
    (3, "Amit", "Analyst")
]

df = spark.createDataFrame(
    data,
    ["id", "name", "role"]
)

df.show()

