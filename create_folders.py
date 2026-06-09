import os

# Create uploads directory structure
folders = ["uploads", "uploads/resumes"]

for folder in folders:
    if not os.path.exists(folder):
        os.makedirs(folder)
        print(f"Created: {folder}")
    else:
        print(f"Already exists: {folder}")

print("\n✅ Upload folders created successfully!")