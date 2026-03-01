# Admin用户创建工具

## 概述
提供了两个Python脚本来创建admin用户，包含完整的SQL操作和bcrypt密码哈希生成。

## 脚本说明

### 1. `create_admin_user.py` - 完整版本
**功能特点**：
- ✅ 完整的错误处理和日志输出
- ✅ 支持命令行参数配置
- ✅ 交互式确认是否重新创建
- ✅ 详细的验证和状态报告
- ✅ 支持自定义数据库连接参数

**使用方法**：
```bash
# 基本使用（使用默认参数）
python tools/create_admin_user.py

# 自定义参数
python tools/create_admin_user.py --host localhost --port 3306 --user root --password 1234 --database 市场 --admin-password admin123

# 强制重新创建
python tools/create_admin_user.py --force

# 查看帮助
python tools/create_admin_user.py --help
```

**参数说明**：
- `--host`: 数据库主机 (默认: localhost)
- `--port`: 数据库端口 (默认: 3306)
- `--user`: 数据库用户名 (默认: root)
- `--password`: 数据库密码 (默认: 1234)
- `--database`: 数据库名称 (默认: 市场)
- `--admin-password`: admin用户密码 (默认: admin)
- `--force`: 强制重新创建admin用户

### 2. `quick_create_admin.py` - 简化版本
**功能特点**：
- ✅ 简单快速，适合日常使用
- ✅ 固定配置，无需参数
- ✅ 自动删除现有admin用户
- ✅ 直接创建新用户

**使用方法**：
```bash
# 直接运行
python tools/quick_create_admin.py
```

## 脚本功能

### 核心功能
1. **密码哈希生成**：使用bcrypt算法生成安全密码哈希
2. **数据库操作**：自动执行SQL语句创建用户
3. **用户验证**：创建后验证用户信息
4. **错误处理**：完整的异常处理和回滚机制

### 创建的用户信息
- **用户名**: `admin`
- **密码**: `admin` (可自定义)
- **真实姓名**: `系统管理员`
- **邮箱**: `admin@qingmei.co`
- **部门**: `管理中心`
- **岗位**: `系统管理员`
- **校区**: `总部`
- **角色**: `admin`
- **状态**: `active`
- **超级用户**: `True`
- **性别**: `男`

## 执行流程

### 完整版本流程
1. 🔌 连接数据库
2. 🔍 检查admin用户是否存在
3. 🗑️ 删除现有admin用户（如果存在且确认）
4. 🔐 生成bcrypt密码哈希
5. 👤 创建新admin用户
6. ✅ 验证创建结果
7. 🔌 关闭数据库连接

### 简化版本流程
1. 🔐 生成bcrypt密码哈希
2. 🔌 连接数据库
3. 🗑️ 删除现有admin用户
4. 👤 创建新admin用户
5. ✅ 验证创建结果
6. 🔌 关闭数据库连接

## 安全特性

### 密码安全
- ✅ 使用bcrypt算法
- ✅ 内置盐值
- ✅ 抗暴力破解
- ✅ 可调节工作因子

### 数据库安全
- ✅ 参数化查询防止SQL注入
- ✅ 事务回滚保证数据一致性
- ✅ 连接池管理
- ✅ 自动关闭连接

## 故障排除

### 常见问题

1. **数据库连接失败**
   ```
   ❌ 数据库连接失败: Access denied for user 'root'@'localhost'
   ```
   **解决**: 检查数据库用户名和密码

2. **模块导入失败**
   ```
   ModuleNotFoundError: No module named 'app.core.security'
   ```
   **解决**: 确保在项目根目录运行脚本

3. **权限不足**
   ```
   ❌ 创建admin用户失败: Access denied
   ```
   **解决**: 确保数据库用户有INSERT权限

### 调试方法

1. **检查数据库连接**
   ```bash
   mysql -u root -p -h localhost -P 3306 市场
   ```

2. **查看用户表结构**
   ```sql
   DESCRIBE users;
   ```

3. **检查现有用户**
   ```sql
   SELECT username, role, status FROM users WHERE username = 'admin';
   ```

## 使用建议

### 开发环境
- 使用简化版本快速创建
- 密码可以简单（如：admin）

### 生产环境
- 使用完整版本，支持自定义参数
- 使用复杂密码
- 定期更换密码

### 测试环境
- 可以多次运行脚本
- 使用 `--force` 参数强制重新创建

## 文件结构

```
tools/
├── create_admin_user.py      # 完整版本脚本
├── quick_create_admin.py     # 简化版本脚本
├── generate_password_hash    # 密码哈希生成工具
└── README_admin_creation.md  # 使用说明文档
```

## 联系信息

如有问题，请联系系统管理员。
