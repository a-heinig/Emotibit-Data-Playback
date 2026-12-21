import csv
from dataclasses import dataclass

@dataclass
class Packet:
    timestamp: int
    number: int
    sampleCount: int
    typeTag: str
    protocolVersion: int
    reliability: int
    values: list[float]     

def loadPackets(filePath):
    # fileSelection = input("Copy & Paste the CSV file path that you would like the reader to use: ").strip("'").strip('"')
    # print(fileSelection)

    

    with open(filePath, newline ='') as csvfile:
        emotibitReader = csv.reader(csvfile, delimiter = ',')
        packets = []
        for row in emotibitReader:
            if row[3] in {"EM", "RB", "TL", "AK", "RD", "ED", "UN", "DC"}:
                continue 
            packet = Packet(int(row[0]), int(row[1]), int(row[2]), row[3], int(row[4]), int(row[5]), 
                        [float(v) for v in row[6:]])
            
            packets.append(packet)
            
        return packets
    
def timePackets(packets):
    return sorted(packets, key = lambda packet: packet.timestamp)
    

      
      
    