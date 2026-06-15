from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "192.168.163.1",
    "username": "admin",
    "password": "cisco123",
}

with ConnectHandler(**device) as conn:
    output = conn.send_command("show ip interface brief")
    print(output)
