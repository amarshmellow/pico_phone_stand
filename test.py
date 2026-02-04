from machine import Pin, PWM
from time import sleep

# light = Pin(18,Pin.OUT)
# 
# 
# while True:
# 
#     light.value(1)
#     sleep(0.5)
#     light.value(0)
#     sleep(0.5)
    
servo1 = PWM(Pin(18))
servo1.freq(50)

def set_angle1(angle):
    duty = int((angle / 180 * 7000) + 1500)
    servo1.duty_u16(duty)
    
    
servo2 = PWM(Pin(20))
servo2.freq(50)

def set_angle2(angle):
    duty = int((angle / 180 * 7000) + 1500)
    servo2.duty_u16(duty)
    
set_angle1(0)
set_angle2(0)

while True:
    for angle in range(0,171, 10):
        set_angle1(angle)
        set_angle2(180-angle)
        print(f"Set to {angle}.")
        sleep(0.5)
    for angle in range(180,9,-10):
        set_angle1(angle)
        set_angle2(180-angle)
        print(f"Set to {angle}.")
        sleep(0.5)