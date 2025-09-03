import json
import os
import csv

output_file = 'C:\\Users\\k.shiladitya.singh\\OneDrive - Accenture\\Documents\\bq_test\\duck_db_project\\music_data.txt'
flat_file='\\Users\\k.shiladitya.singh\\OneDrive - Accenture\\Documents\\bq_test\\duck_db_project\\source_flat_file.txt'
with open(output_file, 'r') as f:
    text=f.readlines()
    for i in text:
        print(i)
       
# /* with open(flat_file, 'w') as ff:
#             writer = csv.DictWriter(ff, fieldnames=i.keys())
#             writer.writeheader()         # Write the column headers (keys)
#             writer.writerow(i)
# print("Data saved successfully in flat file.")
# */