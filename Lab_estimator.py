# Collect user details, file metrics, and internet speeds
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
download_speed_mbps = float(input("Enter download speed in Mbps: "))

if upload_speed_mbps <= 0 or download_speed_mbps <= 0:
    raise ValueError("Upload and download speeds must be greater than 0.")

# Calculate storage in MB/GB and convert MB to megabits (1 Byte = 8 bits)
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8

# Estimate ideal upload and download durations in seconds and minutes
upload_seconds = total_megabits / upload_speed_mbps
upload_minutes = upload_seconds / 60
download_seconds = total_megabits / download_speed_mbps
download_minutes = download_seconds / 60

# Display the final storage and transfer time summary
print("\n--- Storage & Transfer Summary ---")
print("Student:", student_name)
print("Total storage (MB):", round(total_mb, 2))
print("Approx. total storage (GB):", round(total_gb, 2))
print("Ideal upload time (seconds):", round(upload_seconds, 2))
print("Ideal upload time (minutes):", round(upload_minutes, 2))
print("Ideal download time (seconds):", round(download_seconds, 2))
print("Ideal download time (minutes):", round(download_minutes, 2))