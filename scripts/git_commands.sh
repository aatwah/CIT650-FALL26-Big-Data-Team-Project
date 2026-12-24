# initiate repo
git init -b main

# ignore file
cat << 'EOF' > .gitignore
# Ignore large datasets
data/
*.zip
*.csv
*.parquet

# Ignore Python / OS clutter
__pycache__/
*.pyc
.DS_Store
.env
EOF

# after GitHub creation
# 1. Stage all new and modified files in the current directory
git add .

# 2. Save a snapshot of the staged files to the local Git history with comment
git commit -m "Initial commit: Big Data Docker environment and project structure"

# 3. Link your local repository to the remote GitHub repository. only once
git remote add origin https://github.com/aatwah/CIT650-FALL26-Big-Data-Team-Project 

# 4. Upload (push) your local "main" branch commits to GitHub
git push -u origin main

# 5. git pull
# git pull origin main  