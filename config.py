# config.py - 项目配置文件
class AppConfig:
    """应用配置类"""
    # 服务端口
    PORT = 8080
    # 数据库连接地址（模拟）
    DB_URL = "localhost:3306/test_db"
    # 日志开关
    LOG_ENABLE = True

# 实例化配置对象（供其他模块调用）
app_config = AppConfig()