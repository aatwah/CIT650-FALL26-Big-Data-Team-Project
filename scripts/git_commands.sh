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

#after GitHub creation
