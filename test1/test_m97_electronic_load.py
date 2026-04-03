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
        
        # 4. 测试读取功能
        print("4. 测试读取功能...")
        voltage = load.get_voltage()
        current = load.get_current()
        print(f"   当前电压: {voltage:.2f} V")
        print(f"   当前电流: {current:.2f} A")
        time.sleep(1)
        
        # 5. 测试恒流模式
        print("5. 测试恒流模式...")
        test_current = 0.5  # 测试电流值
        load.set_current(test_current)
        print(f"   设置电流: {test_current} A")
        time.sleep(2)
        
        # 读取设置后的电流值
        current = load.get_current()
        print(f"   实际电流: {current:.2f} A")
        time.sleep(1)
        
        # 6. 测试恒压模式
        print("6. 测试恒压模式...")
        test_voltage = 3.3  # 测试电压值
        load.set_voltage(test_voltage)
        print(f"   设置电压: {test_voltage} V")
        time.sleep(2)
        
        # 读取设置后的电压值
        voltage = load.get_voltage()
        print(f"   实际电压: {voltage:.2f} V")
        time.sleep(1)
        
        # 7. 测试恒功率模式
        print("7. 测试恒功率模式...")
        test_power = 1.0  # 测试功率值
        load.set_power(test_power)
        print(f"   设置功率: {test_power} W")
        time.sleep(2)
        
        # 8. 测试恒阻模式
        print("8. 测试恒阻模式...")
        test_resistance = 12.0  # 测试电阻值
        load.set_res(test_resistance)
        print(f"   设置电阻: {test_resistance} Ω")
        time.sleep(2)
        
        # 9. 再次读取数据
        print("9. 再次读取数据...")
        voltage = load.get_voltage()
        current = load.get_current()
        print(f"   当前电压: {voltage:.2f} V")
        print(f"   当前电流: {current:.2f} A")
        
        # 10. 关闭设备
        print("10. 关闭电子负载...")
        load.off()
        print("   关闭命令发送成功")
        
        # 11. 关闭连接
        print("11. 关闭连接...")
        load.close()
        print("   连接已关闭")
        
        print("\n=== 测试完成 ===")
        
    except Exception as e:
        print(f"测试过程中出现错误: {e}")
        try:
            load.close()
        except:
            pass


if __name__ == "__main__":
    test_electronic_load()