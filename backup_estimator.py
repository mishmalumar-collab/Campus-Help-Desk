print("CAMPUS LAB BACKUP ESTIMATOR")

# Get the number of files
num_files = int(input("Enter number of files: "))

while num_files <= 0:
    print("Number of files must be positive.")
    num_files = int(input("Enter number of files: "))

# Calculate total file size
total_size = 0

for i in range(num_files):
    size = float(input("Enter size of file in MB: "))

    while size <= 0:
        print("File size must be greater than zero.")
        size = float(input("Enter size of file in MB: "))

    total_size += size

# Get storage and internet speed
storage = float(input("Enter available storage in GB: "))
speed = float(input("Enter backup speed in Mbps: "))

while storage <= 0 or speed <= 0:
    print("Storage and speed must be positive.")
    storage = float(input("Enter available storage in GB: "))
    speed = float(input("Enter backup speed in Mbps: "))

# Convert storage into MB
storage_mb = storage * 1024

# Calculate estimated time
time = (total_size * 8) / speed

print("\nBACKUP SUMMARY")
print("Total backup size:", total_size, "MB")
print("Available storage:", storage_mb, "MB")
print("Estimated backup time:", time, "seconds")

# Check whether backup fits
if total_size <= storage_mb:
    print("Backup can be completed successfully.")

    remaining = storage_mb - total_size

    if remaining < storage_mb * 0.10:
        print("Warning: Low storage remaining!")
    else:
        print("Sufficient storage will remain.")

else:
    print("Backup cannot be completed. Insufficient storage!")

remaining = storage_mb - total_size
print("Remaining storage:", remaining, "MB")
