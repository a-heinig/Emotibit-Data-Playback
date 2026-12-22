from itertools import pairwise, groupby
import time

from pythonosc.udp_client import SimpleUDPClient

client = SimpleUDPClient("127.0.0.1", 9000)

def timePackets(packets):
    return sorted(packets, key = lambda packet: packet.timestamp)

def playPacket(packets):
    workingData = timePackets(packets)
    
    firstSnippet = 0
    
    timeGroups = []
    
    for timeSnippet, group in groupby(workingData, key = lambda packet: packet.timestamp):

        for packet in group:
            samples = packet.values
            tag = packet.typeTag
            
            client.send_message("/" + tag, samples)
            print("/Emotibit/" + tag, samples)

            if (firstSnippet == 0):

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