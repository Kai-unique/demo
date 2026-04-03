'''
  Programming:  daizhunsheng
  Email: zhunsheng.dai@fonrih.com

'''
import serial
import time
from pymodbus.client.sync import ModbusSerialClient

'''
write
     SalveAddr FunctionCode StartAddr DataLen BytesLen  WriteData    CRC    
        00         10         10 00    00 01     02       00 00     BA 01
read
    SalveAddr  FunctionCode StartAddr Datalen   CRC
        00         03         10 00    00 02   C0 CB
'''
BAUDRATE = 9600
PARITY = serial.PARITY_NONE
BYTESIZE = 8
STOPBITS = 1
TIMEOUT = 1

WRITE_ANSWER = '0x10'
READ_ANSWER = '0x03'
port = "/dev/serial/by-id/usb-FTDI_FT231X_USB_UART_D30BDQ52-ifoo-port0"


class HSPY600Modbus:
    def __init__(self, port='9', bps=9600):
        self.serial = ModbusSerialClient(method='rtu', port=port, baudrate=bps, bytesize=8, parity='N')

    def close(self):
        self.serial.close()

    def set_run_stop(self, rs=0):  # Uint 0
        for a in range(5):
            try:
                if rs == 0:  # stop
                    data = self.serial.write_coil(133, 0, unit=1)
                else:  # start
                    data = self.serial.write_coil(133, 1, unit=1)

                if data.isError():
                    return 'error'
                else:
                    return 'ok'
            except Exception as e:
                print('HSPY communication Err,error:{}, try again ...'.format(e))
                time.sleep(0.5)

    def read_U(self):  # Uint 100v, 1000 --> 100.0V
        for a in range(5):
            try:
                result = self.serial.read_input_registers(address=100, count=1, unit=1)

                if result.isError():
                    return 'err'
                else:
                    return result.registers[0]
            except Exception as e:
                print('HSPY communication Err,error:{}, try again ...'.format(e))
                time.sleep(0.5)

    def read_I(self):  # Uint Uint 1A, 1000 --> 1.000A
        for a in range(5):
            try:
                result = self.serial.read_input_registers(address=101, count=1, unit=1)

                if result.isError():
                    return 'err'
                else:
                    return result.registers[0]
            except Exception as e:
                print('HSPY communication Err,error:{}, try again ...'.format(e))
                time.sleep(0.5)

    def set_U(self, v=0x0000):  # Uint 10v, v = 100 --> 10.0V
        for a in range(5):
            try:
                result = self.serial.write_registers(149, v, unit=1)

                if result.isError:
                    return 'ok'
                else:
                    return 'err'
            except Exception as e:
                print('HSPY communication Err,error:{}, try again ...'.format(e))
                time.sleep(0.5)

    def set_I(self, I=0x0000):  # Uint 1A, I = 1000 --> 1.000A
        for a in range(5):
            try:
                result = self.serial.write_registers(150, I, unit=1)

                if result.isError:
                    return 'ok'
                else:
                    return 'err'
            except Exception as e:
                print('HSPY communication Err,error:{}, try again ...'.format(e))
                time.sleep(0.5)


hspy = HSPY600Modbus('/dev/serial/by-id/sb-FTDI_FT231X_USB_UART_D30F881L-if00-port0')
hspy.set_run_stop(1)  # 打开电源
# u = hspy.read_U()
# i = hspy.read_I()
# hspy.set_U(100)#电压比为1：100（这个100是代码中写入数值）
# print(i)
# print(u)
# hspy.set_U(0)#设置电压为0
# hspy.set_run_stop(1)#电源打开
# hspy.set_U(200)#设置电源为20v
# hspy.set_run_stop(0)#关闭电源
