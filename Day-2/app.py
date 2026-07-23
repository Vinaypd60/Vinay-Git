import subprocess
import os

# Path to your project folder
repo_path = r"C:\Users\vinay\OneDrive\Desktop\Dev-Repo\Vinay-Git"

# Step 1: Initialize Git repository
subprocess.run(["git", "init"], cwd=repo_path)

# Step 2: Create a sample file
file_path = os.path.join(repo_path, "hello.py")
with open(file_path, "w") as f:
    f.write("print('Hello, Git!')\n")

# Step 3: Add file to staging
subprocess.run(["git", "add", "hello.py"], cwd=repo_path)

# Step 4: Commit the file
subprocess.run(["git", "commit", "-m", "Initial commit"], cwd=repo_path)

print("Repository initialized and first commit created!")

