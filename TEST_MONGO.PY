from pymongo import MongoClient

# 
uri = r"mongodb+srv://Voting_user:AFFAN1234@cluster0.yysot19.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(uri)

try:
    print("Connected successfully ✅")
    print(client.list_database_names())
except Exception as e:
    print("Error ❌")
    print(e)