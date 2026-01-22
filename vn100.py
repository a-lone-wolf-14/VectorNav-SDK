from vectornav import Sensor, Registers
import time

PORT = "COM7"
BAUD = 115200
RATE_HZ = 5
DT = 1.0 / RATE_HZ

sensor = Sensor()
sensor.connect(PORT, BAUD)

while True:
    ypr_reg=Registers.Attitude.YawPitchRoll()
    mag_reg=Registers.IMU.Mag()
    sensor.readRegister(ypr_reg)
    sensor.readRegister(mag_reg)
    yaw = ypr_reg.yaw
    pitch = ypr_reg.pitch
    roll = ypr_reg.roll
    mag_x = mag_reg.magX
    mag_y = mag_reg.magY
    mag_z = mag_reg.magZ
    print(f"Yaw: {yaw}, Pitch: {pitch}, Roll: {roll}, MagX: {mag_x}, MagY: {mag_y}, MagZ:{mag_z}")
    time.sleep(DT)