from reader import reader

fileSelection = input("Copy & Paste the CSV file path that you would like the reader to use: ").strip("'").strip('"')

packets = reader(fileSelection)

print(packets)