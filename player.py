from itertools import groupby

from pythonosc.udp_client import SimpleUDPClient


def timePackets(packets):
    return sorted(packets, key = lambda packet: packet.timestamp)


def playPacket(packets, ip, port, stop_event):
    """Send packets over OSC at their original timing.

    Returns True if playback finished, False if stop_event was set first.
    """
    client = SimpleUDPClient(ip, port)
    workingData = timePackets(packets)

    if not workingData:
        return True

    previousTime = workingData[0].timestamp

    for timeSnippet, group in groupby(workingData, key = lambda packet: packet.timestamp):

        timePassed = (timeSnippet - previousTime) * .001

        # Like time.sleep(), but returns True immediately if Stop is pressed.
        if stop_event.wait(timePassed):
            return False

        for packet in group:
            client.send_message("/" + packet.typeTag, packet.values)

        previousTime = timeSnippet

    return True
