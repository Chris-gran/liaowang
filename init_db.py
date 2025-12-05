import sqlite3
import datetime

# 创建数据库连接
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# 创建用户表
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
)
''')

# 创建数据源表
cursor.execute('''
CREATE TABLE IF NOT EXISTS datasources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    url TEXT,
    crawl_date TEXT NOT NULL,
    save_date TEXT DEFAULT CURRENT_TIMESTAMP,
    keywords TEXT
)
''')

# 创建报告表
cursor.execute('''
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    generated_at TEXT DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'pending'
)
''')

# 检查是否已有管理员用户
cursor.execute('SELECT * FROM users WHERE username = ?', ('admin',))
admin_user = cursor.fetchone()

# 如果没有管理员用户，则创建
if not admin_user:
    cursor.execute('''
    INSERT INTO users (username, password, created_at)
    VALUES (?, ?, ?)
    ''', ('admin', 'admin888', datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    print('管理员用户已创建：用户名=admin，密码=admin888')

# 提交事务并关闭连接
conn.commit()
conn.close()

print('数据库初始化完成！')