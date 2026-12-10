
import re

def parse_sdwan_policy(output):
    result = {}

    current_policy = None
    current_vpn = None
    current_counter = None

    for line in output.splitlines():
        line = line.strip()

        if not line or line.startswith("vm40#"):
            continue

        # Policy name
        match = re.match(r"data-policy-filter\s+(\S+)", line)
        if match:
            current_policy = match.group(1)
            result[current_policy] = {}
            continue

        # VPN name
        match = re.match(r"data-policy-vpnlist\s+(\S+)", line)
        if match:
            current_vpn = match.group(1)
            result[current_policy][current_vpn] = {}
            continue

        # Counter name
        match = re.match(r"data-policy-counter\s+(\S+)", line)
        if match:
            current_counter = match.group(1)
            result[current_policy][current_vpn][current_counter] = {
                "packets": 0,
                "bytes": 0
            }
            continue

        # Packet count
        match = re.match(r"packets\s+(\d+)", line)
        if match:
            result[current_policy][current_vpn][current_counter]["packets"] = int(match.group(1))
            continue

        # Byte count
        match = re.match(r"bytes\s+(\d+)", line)
        if match:
            result[current_policy][current_vpn][current_counter]["bytes"] = int(match.group(1))

    return result


# Example usage
output = """
vm40#show sdwan policy data-policy-filter

data-policy-filter DP_HUB_LOCAL_FROM_TUNNEL

 data-policy-vpnlist VPN1

  data-policy-counter default_action_count

   packets 0

   bytes   0

  data-policy-counter FROM_TUNNEL_SAME_VPN_SC

   packets 62786

   bytes   5717728

  data-policy-counter FROM_TUNNEL_SAME_VPN_SC2

   packets 434644

   bytes   548741762

 data-policy-vpnlist VPN2

  data-policy-counter default_action_count

   packets 0

   bytes   0

  data-policy-counter FROM_TUNNEL_DIFF_VPN_SC

   packets 0

   bytes   0
"""

parsed_data = parse_sdwan_policy(output)

print(parsed_data)
