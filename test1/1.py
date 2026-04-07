from m97_electronic_load import ElectronicLoad
import time


def test_electronic_load():
    """测试电子负载功能"""
    print("=== 电子负载测试程序 ===")
    
    # 设备配置
    port = 'COM3'  # 根据实际串口修改
    slave_address = 1
    
    try:
        # 1. 初始化设备
        print("1. 初始化电子负载...")
        load = ElectronicLoad(port, slave_address)
        print("   初始化成功")
        
        # 2. 测试关闭功能（确保初始状态）
        print("2. 测试关闭功能...")
        load.off()
        print("   关闭命令发送成功")
        time.sleep(1)
        
        # 3. 测试开启功能
        print("3. 测试开启功能...")
        load.on()
        print("   开启命令发送成功")
        time.sleep(1)
        
        # 4. 进入 LIST 模式
        print("4. 进入 LIST 模式...")
        load.serial.write_registers(0xA00, 27, unit=load.addr)
        time.sleep(0.5)
        print("   进入 LIST 模式成功")

        # 5. 启动 LIST 自动运行（核心！）
        print("5. 启动 LIST 自动运行...")
        load.serial.write_registers(0xA00, 127, unit=load.addr)
        print("   LIST 模式已启动，负载自动跑电流序列...")

        # 6. 等待序列执行完成（总时间：1+2+3=6秒）
        print("6. 等待序列执行完成...")
        time.sleep(6)

        # 7. 停止 LIST
        print("7. 停止 LIST...")
        load.serial.write_registers(0xA00, 43, unit=load.addr)
        print("   LIST 运行完成")
        
        # 8. 关闭连接
        print("8. 关闭连接...")
        load.close()
        print("   连接已关闭")
        a = 5
        b = 10
        print(a+b)
        print("")
        
    except Exception as e:
        print(f"测试过程中出现错误: {e}")
        try:
            load.close()
        except:
            pass


if __name__ == "__main__":
    test_electronic_load()
