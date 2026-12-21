from itertools import pairwise, groupby

def timePackets(packets):
    return sorted(packets, key = lambda packet: packet.timestamp)

def playPacket(packets):
    workingData = timePackets(packets)
    
    #group by function