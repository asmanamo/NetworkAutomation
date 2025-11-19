import re
import ipaddress

log = """
[INFO] Device R1 connected from 2001:0db8:85a3:0000:0000:8a2e:0370:7334
[INFO] Device R2 connected from 2001:db8::1
[INFO] Device R3 connected from ::1
[INFO] Device R4 connected from fe80::a:b:c:d
[INFO] Device R5 connected from ff02::1
[INFO] Device R6 connected from fd00::abcd:1234
[INFO] Device R7 connected from ::ffff:192.0.2.128
[INFO] Device R8 connected from 2001:db8:abcd:0012::0
[INFO] Device R9 connected from 2001:db8:0:0:0:0:2:1
[INFO] Device R10 connected from ::abcd
[INFO] Device R11 connected from 2001:db8:0:0:0:0:0:1
[INFO] Device R12 connected from 2001:db8:0:0::1
[INFO] Device R13 connected from 2001:db8::2:1
[INFO] Device R14 connected from ::ffff:c000:280
[INFO] Device R15 connected from :280
[INFO] Device R16 connected from 8.1:2
"""

# Extended regex to include IPv4-mapped IPv6
ipv6_pattern = re.compile(
    r'\b(?:'
    r'(?:[A-Fa-f0-9]{1,4}:){7}[A-Fa-f0-9]{1,4}|'          # full
    r'(?:[A-Fa-f0-9]{1,4}:){1,7}:|'                       # trailing ::
    r'(?:[A-Fa-f0-9]{1,4}:){1,6}:[A-Fa-f0-9]{1,4}|'        # compressed
    r'(?:[A-Fa-f0-9]{1,4}:){1,5}(?::[A-Fa-f0-9]{1,4}){1,2}|'
    r'(?:[A-Fa-f0-9]{1,4}:){1,4}(?::[A-Fa-f0-9]{1,4}){1,3}|'
    r'(?:[A-Fa-f0-9]{1,4}:){1,3}(?::[A-Fa-f0-9]{1,4}){1,4}|'
    r'(?:[A-Fa-f0-9]{1,4}:){1,2}(?::[A-Fa-f0-9]{1,4}){1,5}|'
    r'[A-Fa-f0-9]{1,4}:(?:(?::[A-Fa-f0-9]{1,4}){1,6})|'
    r':(?:(?::[A-Fa-f0-9]{1,4}){1,7}|:)|'
    r'::(?:ffff:)?(?:\d{1,3}\.){3}\d{1,3}'                # IPv4-mapped
    r')\b'
)

matches = ipv6_pattern.findall(log)

print("Extracted IPv6 addresses and validation:\n")
for ip in matches:
    try:
        ipaddress.IPv6Address(ip)
        print(f"{ip:<40} ✅ Valid IPv6")
    except ValueError:
        print(f"{ip:<40} ❌ Invalid IPv6")

