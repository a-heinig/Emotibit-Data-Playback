from itertools import pairwise, groupby
import time

def timePackets(packets):
    return sorted(packets, key = lambda packet: packet.timestamp)

def playPacket(packets):
    workingData = timePackets(packets)
    
    firstSnippet = 0
    
    for timeSnippet, group in groupby(workingData, key = lambda packet: packet.timestamp):
       
        if (firstSnippet is 0):
            
            firstSnippet = timeSnippet
            
            print(timeSnippet)
            continue
        
        
        print(timeSnippet)
        
        
        secondSnippet = timeSnippet
        
        timePassed = (secondSnippet - firstSnippet) * .001
        
        print(timePassed)
       
        time.sleep(timePassed)
        
        
        firstSnippet = secondSnippet
    
    #group by function