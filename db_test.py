"""
c.execute("CREATE TABLE ...")     建空表
c.execute("INSERT INTO ...")      写进去
c.execute("SELECT * FROM t")      读出来
"""

"""
execute = 一个传话的方法 它不认识内容，只负责「把这句话带给那个文件」
c.execute("CREATE TABLE ...")   带给文件 → 它听到"建表" → 建表
c.execute("INSERT ...")         带给文件 → 它听到"插入" → 插入
c.execute("SELECT ...")         带给文件 → 它听到"查询" → 查询
"""

import sqlite3 # 储存数据工具
conn = sqlite3.connect("test.db") # 打开一个叫 test.db 的文件（没有就新建）
c = conn.cursor() # 从文件那里拿一个"写字的手"
# 在这个文件创建一张空表
c.execute("""
    CREATE TABLE IF NOT EXISTS attempts(
    id INTEGER PRIMARY KEY,
    answer TEXT,
    question TEXT,
    ok INTEGER,
    created_at TEXT
    )""")

# 往里填东西
c.execute("""INSERT INTO attempts (question, answer, ok, created_at) VALUES 
('list 和 tuple 的区别?', 'list 能改，tuple 不能改', 1, '2026-11-30')""")
c.execute("""INSERT INTO attempts (question, answer, ok, created_at) VALUES 
('== 和 is 的区别?', '不知道', 0, '2026-11-30')""")
c.execute("""INSERT INTO attempts (question, answer, ok, created_at) VALUES 
('函数不写 return 会怎样?', '返回 None', 1, '2026-11-30')""")
conn.commit() # 存档

print("---全部---")
for row in c.execute("SELECT * FROM attempts"): # 把存的东西读出来
    print(row) 


print("--- 只答对的 ---")
for row in c.execute("SELECT * FROM attempts WHERE ok = 1"): # WHERE 待条件查
    print(row)






