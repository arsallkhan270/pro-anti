import os

# Files to fix
files = [
    'run.py',
    'app/__init__.py',
    'app/models.py',
    'app/routes.py',
    'app/templates/base.html',
    'app/templates/login.html',
    'app/templates/register.html',
    'app/templates/dashboard.html',
    'app/templates/add_expense.html',
    'app/templates/analytics.html'
]

for file_path in files:
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove markdown code blocks
        content = content.replace('```python\n', '')
        content = content.replace('```html\n', '')
        content = content.replace('\n```', '')
        content = content.replace('\n.\n```', '')
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Fixed: {file_path}')

print('All files fixed successfully!')
