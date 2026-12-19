# 1. 导入 pymysql 模块
import pymysql

# 2. 创建连接对象
# host：MySQL 主机地址
# port：MySQL 端口，默认是 3306
# user：用户名
# password：密码
# database：数据库名称
# charset：通信编码，推荐使用 utf8mb4
def get_connection():
    """创建并返回一个 MySQL 连接。"""
    return pymysql.connect(
        host="localhost",
        port=3306,
        user="admin",
        password="admin",
        database="learn_mysql",
        charset="utf8mb4",
    )


# 3. 获取游标，用于执行 SQL
# cursor = conn.cursor()

def run_main():
    """查询一条数据。"""
    conn = get_connection()

    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM user;")
            row = cursor.fetchone()
            print(row)
    finally:
        conn.close()

def many():
    """查询多条数据。"""
    conn = get_connection()

    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT nickname, age FROM user;")
            rows = cursor.fetchall()

            for row in rows:
                print(row)
    finally:
        conn.close()

def edit_one(type):
    """修改一条数据"""
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            if type == "add":
                sql = """
                    INSERT INTO user (username, age, nickname)
                    VALUES (%s, %s, %s)
                """
                data = ("coffee", 5, "cf")
                cursor.execute(sql, data)
                conn.commit()

                print(f"新增成功，影响行数: {cursor.rowcount}")
                print(f"新数据 id: {cursor.lastrowid}")
                return True
            elif type == "edit":
                sql = "UPDATE user SET nickname = 'Cf' WHERE id = 4"
                cursor.execute(sql)
                conn.commit()
                print(f"编辑数据成功，影响行数: {cursor.rowcount}")
            elif type == "remove":
                sql = "DELETE FROM user where id = 4"
                cursor.execute(sql)
                conn.commit()
                print(f"删除数据成功，影响行数: {cursor.rowcount}")
    except pymysql.err.IntegrityError as exc:
        conn.rollback()

        if exc.args[0] == 1062:
            print(f"新增失败: 存在重复的唯一键: {exc}")
            return False
        # 其他完整性错误，暂不知道如何处理，完整抛出
        raise
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()