server_name = input("Enter server name: ")
cpu_usage = float(input("Enter CPU usage: "))
memory_usage = float(input("Enter memory usage: "))

print("Server name:", server_name)
print("Memory usage:",memory_usage)
print("CPU usage:",cpu_usage)

if cpu_usage >= 90 or memory_usage >= 90:
    print("CRITICAL")
elif cpu_usage >= 70 or memory_usage >= 70:
    print("WARNING")
else:
    print("HEALTHY")
