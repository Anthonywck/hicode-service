# test_db_connection.py
import pymysql
from config.config import MYSQL_HOST, MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE

def test_mysql_connection():
    """测试MySQL数据库连接"""
    try:
        # 创建连接
        connection = pymysql.connect(
            host=MYSQL_HOST,
            port=MYSQL_PORT,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE,
            charset='utf8mb4'
        )
        
        print("✅ MySQL连接成功!")
        
        # 测试查询
        with connection.cursor() as cursor:
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"MySQL版本: {version[0]}")
            
            # 检查prompt表是否存在
            cursor.execute("SHOW TABLES LIKE 'prompt'")
            table_exists = cursor.fetchone()
            if table_exists:
                print("✅ prompt表已存在")
                
                # 查询表结构
                cursor.execute("DESCRIBE prompt")
                columns = cursor.fetchall()
                print("prompt表结构:")
                for column in columns:
                    print(f"  - {column[0]}: {column[1]}")
                    
                # 查询数据
                cursor.execute("SELECT COUNT(*) FROM prompt")
                count = cursor.fetchone()
                print(f"prompt表记录数: {count[0]}")
            else:
                print("⚠️ prompt表不存在")
        
        connection.close()
        return True
        
    except Exception as e:
        print(f"❌ MySQL连接失败: {e}")
        return False

if __name__ == "__main__":
    test_mysql_connection() 