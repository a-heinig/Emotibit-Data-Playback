import csv

fileSelection = input("Copy & Paste the CSV file path that you would like the reader to use: ").strip("'").strip('"')
print(fileSelection)

with open(fileSelection, newline ='') as csvfile:
    emotibitReader = csv.reader(csvfile, delimiter = ',')
    for row in emotibitReader:
        print(", ".join(row))