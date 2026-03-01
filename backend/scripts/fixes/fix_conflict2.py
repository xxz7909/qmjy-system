import re

files = [
    'app/models/market/__init__.py',
]

for filepath in files:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 删除冲突标记，保留所有代码
        content = re.sub(r'<<<<<<< HEAD\n', '', content)
        content = re.sub(r'=======\n', '', content)
        content = re.sub(r'>>>>>>> [a-f0-9]+\n', '', content)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f'Fixed: {filepath}')
    except Exception as e:
        print(f'Error: {filepath}: {e}')
