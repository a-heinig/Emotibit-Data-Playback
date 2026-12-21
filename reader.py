import csv
from dataclasses import dataclass

fileSelection = input("Copy & Paste the CSV file path that you would like the reader to use: ").strip("'").strip('"')
print(fileSelection)

@dataclass
class Packet:
    timestamp: int
    number: int
    sampleCount: int
    typeTag: str
    protocolVersion: int
    reliability: int
    values: list[float]
    

with open(fileSelection, newline ='') as csvfile:
    emotibitReader = csv.reader(csvfile, delimiter = ',')
    for row in emotibitReader:
       if row[3] in {"EM", "RB", "TL", "AK", "RD", "ED", "UN", "DC"}:
           continue 
       packet = Packet(int(row[0]), int(row[1]), int(row[2]), row[3], int(row[4]), int(row[5]))
       
       # Need to get the list of data (if there is more than one column of data)
       for (value in float(row[6])):
       print (packet)
      
      
    