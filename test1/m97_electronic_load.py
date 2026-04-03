from pymodbus.client.sync import ModbusSerialClient
import struct
import time


class ElectronicLoad:
    def __init__(self, port, slaveaddress, bps=9600, timeout=0.5):
        self.serial = ModbusSerialClient(method='rtu', port=port, baudrate=bps, bytesize=8, parity='N')
        self.res = self.serial.connect()
        self.addr = slaveaddress

    def connect(self):
        self.serial.connect()

    def close(self):
        self.serial.close()

    def on(self):
        self.serial.write_registers(0xA00, 42, unit=self.addr)

    def off(self):
        self.serial.write_registers(0xA00, 43, unit=self.addr)

    def set_current(self, current):
        current = list(struct.unpack('!2H', struct.pack('!f', float(current))))
        self.serial.write_registers(0xA01, current, unit=self.addr)
        self.serial.write_registers(0xA00, 1, unit=self.addr)
        self.serial.write_registers(0xA00, 42, unit=self.addr)

    def set_voltage(self, voltage):
        voltage = list(struct.unpack('!2H', struct.pack('!f', float(voltage))))
        self.serial.write_registers(0xA03, voltage, unit=self.addr)
        self.serial.write_registers(0xA00, 2, unit=self.addr)
        self.serial.write_registers(0xA00, 42, unit=self.addr)

    def set_power(self, power):
        power = list(struct.unpack('!2H', struct.pack('!f', float(power))))
        self.serial.write_registers(0xA05, power, unit=self.addr)
        self.serial.write_registers(0xA00, 3, unit=self.addr)
        self.serial.write_registers(0xA00, 42, unit=self.addr)

    def set_res(self, res):
        res = list(struct.unpack('!2H', struct.pack('!f', float(res))))
        self.serial.write_registers(0xA07, res, unit=self.addr)
        self.serial.write_registers(0xA00, 4, unit=self.addr)
        self.serial.write_registers(0xA00, 42, unit=self.addr)

    def get_current(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_holding_registers(0xB02, 2, unit=self.addr)
            if data.isError() == False:
                cur = struct.unpack('!f', struct.pack('!2H', *data.registers))[0]
                return cur
            else:
                continue

    def get_voltage(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_holding_registers(0xB00, 2, unit=self.addr)
            if data.isError() == False:
                vol = struct.unpack('!f', struct.pack('!2H', *data.registers))[0]
                return vol
            else:
                continue

    def set_current_max(self, current_max):
        current_max = list(struct.unpack('!2H', struct.pack('!f', float(current_max))))
        self.serial.write_registers(0xA34, current_max, unit=self.addr)

    def set_voltage_max(self, voltage_max):
        voltage_max = list(struct.unpack('!2H', struct.pack('!f', float(voltage_max))))
        self.serial.write_registers(0xA36, voltage_max, unit=self.addr)

    def set_power_max(self, power_max):
        power_max = list(struct.unpack('!2H', struct.pack('!f', float(power_max))))
        self.serial.write_registers(0xA38, power_max, unit=self.addr)

    def get_current_max(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_holding_registers(0xA34, 2, unit=self.addr)
            if data.isError() == False:
                cur_max = struct.unpack('!f', struct.pack('!2H', *data.registers))[0]
                return cur_max
            else:
                continue

    def get_voltage_max(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_holding_registers(0xA36, 2, unit=self.addr)
            if data.isError() == False:
                vol_max = struct.unpack('!f', struct.pack('!2H', *data.registers))[0]
                return vol_max
            else:
                continue

    def get_power_max(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_holding_registers(0xA38, 2, unit=self.addr)
            if data.isError() == False:
                pow_max = struct.unpack('!f', struct.pack('!2H', *data.registers))[0]
                return pow_max
            else:
                continue

    def get_input_state(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_coils(0x510, 1, unit=self.addr)
            if data.isError() == False:
                return data.bits[0]
            else:
                continue

    def get_over_current_flag(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_coils(0x520, 1, unit=self.addr)
            if data.isError() == False:
                return data.bits[0]
            else:
                continue

    def get_over_voltage_flag(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_coils(0x521, 1, unit=self.addr)
            if data.isError() == False:
                return data.bits[0]
            else:
                continue

    def get_over_power_flag(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_coils(0x522, 1, unit=self.addr)
            if data.isError() == False:
                return data.bits[0]
            else:
                continue

    def get_over_heat_flag(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_coils(0x523, 1, unit=self.addr)
            if data.isError() == False:
                return data.bits[0]
            else:
                continue

    def get_reverse_flag(self):
        for a in range(5):
            time.sleep(0.5)
            data = self.serial.read_coils(0x524, 1, unit=self.addr)
            if data.isError() == False:
                return data.bits[0]
            else:
                continue


# g_M97 = ElectronicLoad('/dev/serial/by-id/usb-Prolific_Technology_Inc._USB-Serial_Controller-if00-port0', 1)
# print("connect")
# g_M97.connect()
# # print("set_current")
# g_M97.off()
# # g_M97.set_current(float(3))
# # g_M97.set_res(float(10))
# vout1 = int(g_M97.get_voltage()*100)
# # g_M97.on()
# print(vout1)
# time.sleep(3)
# print(g_M97.get_voltage())
# print(g_M97.get_current())
