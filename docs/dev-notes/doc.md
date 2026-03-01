员工管理操作的权限要求
需要管理员权限的操作：
以下操作需要账户满足其中之一条件：

role = ADMIN（管理员角色）
role = MANAGER（经理角色）
is_superuser = true（超级用户）
受保护的操作包括：

✅ 新增员工 (POST /api/v1/config/user-permissions)
✅ 删除员工 (DELETE /api/v1/config/user-permissions/{user_id})
✅ 编辑员工权限 (PUT /api/v1/config/user-permissions/{user_id})
不需要特殊权限的操作：
📋 查看员工列表 (GET /api/v1/config/user-permissions)
📋 查看员工详情 (GET /api/v1/config/user-permissions/{user_id})
如何获得管理员权限？
你需要在数据库中将用户设置为管理员角色：

-- 方法1：设置为管理员角色
UPDATE public.users 
SET role = 'admin' 
WHERE username = 'your_username';

-- 方法2：设置为经理角色
UPDATE public.users 
SET role = 'manager' 
WHERE username = 'your_username';

-- 方法3：设置为超级用户
UPDATE public.users 
SET is_superuser = true 
WHERE username = 'your_username';
检查当前用户权限：
SELECT username, real_name, role, is_superuser, department, position
FROM public.users 
WHERE username = 'your_username';
如果你当前使用的账户role不是admin或manager，且is_superuser不是true，那就需要先在数据库中更新权限才能执行员工管理操作