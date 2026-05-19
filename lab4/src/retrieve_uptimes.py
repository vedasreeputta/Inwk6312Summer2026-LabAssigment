from netmiko import Netmiko

devices = [
    {"device_type": "cisco_ios", "ip": "192.168.1.101", "username": "student", "password": "Meilab123", "port": "22"},
    {"device_type": "cisco_ios", "ip": "192.168.1.102", "username": "student", "password": "Meilab123", "port": "22"},
    {"device_type": "cisco_ios", "ip": "192.168.1.103", "username": "student", "password": "Meilab123", "port": "22"},
    {"device_type": "cisco_ios", "ip": "192.168.1.104", "username": "student", "password": "Meilab123", "port": "22"},
]

for device in devices:
    net_connect = Netmiko(**device)

    output = net_connect.send_command("show version")

    net_connect.disconnect()

    # ---------------- UPTIME ----------------
    uptime_index = output.find("uptime is")
    uptime_text = output[uptime_index:uptime_index + 40]

    # ---------------- CONFIG REGISTER ----------------
    cfg_index = output.find("Configuration register is")
    cfg_text = output[cfg_index:cfg_index + 40]

    print("\n==============================")
    print(device["ip"])
    print("==============================")
    print("Uptime: " + uptime_text)
    print("Config Register: " + cfg_text)
