import re
from tabulate import tabulate

log_data = """[2025-11-12 11:22:45] Interface: eth0  IP: 192.168.10.5/24  Gateway: 192.168.10.1
[2025-11-12 11:22:46] Interface: eth1  IP: 10.0.0.5/8  Gateway: 10.0.0.1
[2025-11-12 11:22:47] Interface: eth2  IP: 172.16.5.25/16  Gateway: 172.16.0.1
[2025-11-12 11:22:48] Interface: wan0  IP: 100.64.10.2/30  Gateway: 100.64.10.1
[2025-11-12 11:22:49] Interface: mgmt0 IP: 192.0.2.10/24  Gateway: 192.0.2.1
"""

# Regex patterns
interface_pattern = r'Interface:\s+(?P<interface>\w+)'
ip_pattern = r'(?P<ip>(?:\d{1,3}\.){3}\d{1,3})'
cidr_pattern = r'/(?P<cidr>\d{1,2})'
gateway_pattern = r'Gateway:\s+(?P<gateway>(?:\d{1,3}\.){3}\d{1,3})'

# Full pattern
pattern = re.compile(rf'{interface_pattern}.*{ip_pattern}{cidr_pattern}.*{gateway_pattern}')

# Parse results
interface_info = []
for match in pattern.finditer(log_data):
    interface_info.append({
        'interface': match.group('interface'),
        'ip': match.group('ip'),
        'cidr': match.group('cidr'),
        'gateway': match.group('gateway')
    })

# Print table
print(tabulate(interface_info, headers="keys"))

