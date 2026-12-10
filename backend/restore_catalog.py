# Quick script to restore CourseCatalog from git if needed
import subprocess
subprocess.run(['git', 'checkout', '/app/frontend/src/components/CourseCatalog.jsx'], cwd='/app')
print("File restored from git")
