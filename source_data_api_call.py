import requests
import json
import os
import csv
## making api call and saving in json format
output_file = 'C:\\Users\\k.shiladitya.singh\\OneDrive - Accenture\\Documents\\bq_test\\duck_db_project\\music_data.txt'
url = "https://fakestoreapi.com/products" 
response = requests.get(f"{url}") # Sample API
data=response.json()
with open(output_file, "a") as file:
                if os.path.getsize(output_file) > 0:  
                    file.write(",\n")
                json.dump(data,file)
print("Data saved successfully in output.txt")


