from reader import loadPackets
from reader import timePackets

fileSelection = input("Copy & Paste the CSV file path that you would like the reader to use: ").strip("'").strip('"')

packets = loadPackets(fileSelection)

sort = timePackets(packets)

print(sort)

