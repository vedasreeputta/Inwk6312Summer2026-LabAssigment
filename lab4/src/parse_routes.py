from netmiko import Netmiko

device = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
    "port": "22"
}

net_connect = Netmiko(**device)

output = net_connect.send_command("show ip route", use_textfsm=True)

net_connect.disconnect()

for route in output:
    print("\nProtocol:", route.get("protocol"))
    print("Network:", route.get("network"))
    print("Distance:", route.get("distance"))
    print("Metric:", route.get("metric"))
