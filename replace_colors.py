import re

file_path = '/Users/rius/ecatepec-ia/index.html'

with open(file_path, 'r') as f:
    content = f.read()

# Variables
content = content.replace('--blue-glow', '--primary-glow')
content = content.replace('--orange-glow', '--secondary-glow')
content = content.replace('#00f0ff', '#ffcc00')
content = content.replace('#ff5500', '#ff0000')

# RGBA functions
content = content.replace('rgba(0, 240, 255', 'rgba(255, 204, 0')
content = content.replace('rgba(255, 85, 0', 'rgba(255, 0, 0')

# Classes
content = content.replace('gradient-text-blue', 'gradient-text-primary')
content = content.replace('gradient-text-orange', 'gradient-text-secondary')

# Text variations
content = content.replace('#e0f0ff', '#fff0cc')
content = content.replace('#ffddaa', '#ffcccc')

with open(file_path, 'w') as f:
    f.write(content)

print("Colors successfully updated in index.html.")
