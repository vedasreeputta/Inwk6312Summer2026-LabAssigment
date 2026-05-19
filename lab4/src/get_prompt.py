from netmiko import Netmiko

# List of all routers
devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": "22",
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": "22",
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.103",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": "22",
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.104",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": "22",
    }
]

# Loop through all routers
for device in devices:

    print("\n==============================")
    print(f"Connecting to {device['ip']}")
    print("==============================")

    # Connect to router
    net_connect = Netmiko(**device)

    # Show default prompt
    print(f"Default prompt: {net_connect.find_prompt()}")

    # Enter disable mode
    net_connect.send_command_timing("disable")
    print(f"Disable command: {net_connect.find_prompt()}")

    # Return to enable mode
    net_connect.enable()
    print(f"Enable command: {net_connect.find_prompt()}")

    # Disconnect session
    net_connect.disconnect()
