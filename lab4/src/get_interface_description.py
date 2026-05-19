from netmiko import ConnectHandler

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": "22"
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "port": "22"
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.103",
        "username": "student",
        "password": "Meilab123",
        "port": "22"
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.104",
        "username": "student",
        "password": "Meilab123",
        "port": "22"
    }
]

commands = [
    "show interface description",
    "show ip interface brief",
    "show ip route",
    "show version"
]

for device in devices:
    net_connect = ConnectHandler(**device)

    print("\n" + "=" * 80)
    print("DEVICE:", device["ip"])
    print("=" * 80)

    for cmd in commands:
        print("\nCOMMAND:", cmd)
        print("-" * 50)

        output = net_connect.send_command(cmd)
        print(output)

    net_connect.disconnect()
