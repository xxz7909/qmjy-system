import re

with open('app/core/database.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 删除冲突标记，保留所有代码
content = re.sub(r'<<<<<<< HEAD\n', '', content)
content = re.sub(r'=======\n', '', content)
content = re.sub(r'>>>>>>> [a-f0-9]+\n', '', content)

with open('app/core/database.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed!')
