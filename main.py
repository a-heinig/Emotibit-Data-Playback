from reader import loadPackets
from player import playPacket

fileSelection = input("Copy & Paste the CSV file path that you would like the reader to use: ").strip("'").strip('"')

packets = loadPackets(fileSelection)

sort = playPacket(packets)

print(sort)

