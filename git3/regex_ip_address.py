import re

output = """
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0      192.168.1.1     YES manual up                    up
GigabitEthernet0/1      10.0.0.1        YES manual up                    up
GigabitEthernet0/2      unassigned      YES unset  administratively down down
Loopback0              1.1.1.1         YES manual up                    up
"""

pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

ip_addresses = re.findall(pattern, output)

for ip in ip_addresses:
    print(ip)


"""import re

output = 
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0      192.168.1.1     YES manual up                    up
GigabitEthernet0/1      10.0.0.1        YES manual up                    up
GigabitEthernet0/2      unassigned      YES unset  administratively down down
Loopback0              1.1.1.1         YES manual up                    up


#pattern = r'\b(?.\d{1,3}\.){3}\d{1,3}\b'
pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
ip_addresses = re.findall(pattern, output)

for ip in ip_addresses:
    print(ip)
"""
