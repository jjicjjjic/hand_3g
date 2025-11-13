# from pymodbus.client.sync import ModbusTcpClient

# IP, PORT, UNIT = "169.254.186.72", 502, 1
# client = ModbusTcpClient(IP, port=PORT)
# assert client.connect()

# # 현재 위치 읽기 (Input 2..13)
# r = client.read_input_registers(address=2, count=12, unit=UNIT)
# print("pos raw:", r.registers)

# # 10.0도(0.1도 단위)로 12축 목표 설정 (Holding 72..83)
# angles = [0, 0, 20, -50, 0, 0, 50, 50, 0, 0, 50, 50]
# values = [int(a*10) for a in angles]

# client.write_registers(address=72, values=values, unit=UNIT)

# # STEP=100 (Holding 64)
# client.write_register(address=64, value=100, unit=UNIT)

# # START_MOTION=1 (Holding 63)
# client.write_register(address=63, value=1, unit=UNIT)

# client.close()

from pymodbus.client.sync import ModbusTcpClient

IP, PORT, UNIT = "169.254.186.72", 502, 1
client = ModbusTcpClient(IP, port=PORT)
assert client.connect()

# 현재 위치 읽기
r = client.read_input_registers(address=2, count=12, unit=UNIT)
print("pos raw:", r.registers)

# 목표 각도 (도 단위)
# angles = [-80, 0, 120, 80, -100, 0, 140, 0, 70, 0, 140, 0]
# angles = [-75, 0, 110, 90, -75, 0, 110, 90, 105, 15, 110, 90] # spoon grasp
# angles = [-75, 0, 60, 60, -75, 0, 60, 60, 105, 15, 60, 60] # spoon release

# angles = [0, 0, 110, 30, 0, -20, 110, 30, 0, 20, 110, 30] # cushion grasp
angles = [0, 0, 40, 0, 0, 0, 40, 0, 0, 0, 40, 0] # cushion release

# 음수 -> 2의 보수 변환 (Modbus는 unsigned 16-bit)
def to_unsigned16(value):
    if value < 0:
        value = 65536 + value  # 2's complement
    return value

values = [to_unsigned16(int(a * 10)) for a in angles]  # 0.1도 단위
print("converted values:", values)

# 목표 각도 전송 (Holding 72..83)
client.write_registers(address=72, values=values, unit=UNIT)

# STEP=100 (Holding 64)
client.write_register(address=64, value=100, unit=UNIT)

# START_MOTION=1 (Holding 63)
client.write_register(address=63, value=1, unit=UNIT)

client.close()
