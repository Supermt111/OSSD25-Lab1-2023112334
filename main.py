# main.py - 项目主程序（用户登录功能）
def user_login(username, password):
    """模拟用户登录验证"""
    # 预设测试账号
    valid_username = "admin"
    valid_password = "123456"
    
    if username == valid_username and password == valid_password:
        return True, "登录成功！欢迎使用系统~"
    else:
        return False, "登录失败！用户名或密码错误"

# 测试代码
if __name__ == "__main__":
    print("=== 用户登录系统 ===")
    input_username = input("请输入用户名：")
    input_password = input("请输入密码：")
    
    success, message = user_login(input_username, input_password)
    print(message)
#这是一行注释
# R5-B1：修改登录密码和提示语  # B1专属注释
#又一行注释
# C4分支R4要求：添加专属功能标记  # C4专属注释
# B2专属注释
