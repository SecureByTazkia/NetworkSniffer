from scapy.all import sniff, IP

from scapy.all import *

def packet_handler(packet):

    if IP in packet:

        print("\n===================")
        print("Source IP      :", packet[IP].src)
        print("Destination IP :", packet[IP].dst)

        if TCP in packet:
            print("Protocol       : TCP")

        elif UDP in packet:
            print("Protocol       : UDP")

        elif ICMP in packet:
            print("Protocol       : ICMP")

        else:
            print("Protocol       : Other")

sniff(prn=packet_handler, store=False)