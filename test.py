from machine import Pin, PWM
from time import sleep
import random

button1 = Pin(11,Pin.IN,Pin.PULL_UP)
button2 = Pin(13,Pin.IN,Pin.PULL_UP)

servo1 = PWM(Pin(18))
servo1.freq(50)
servo2 = PWM(Pin(20))
servo2.freq(50)

def set_angle1(angle):
    duty = int((angle / 180 * 7000) + 1500)
    servo1.duty_u16(duty)
    
def set_angle2(angle):
    duty = int((angle / 180 * 7000) + 1500)
    servo2.duty_u16(duty)
    
val = 0
set_angle1(val)
set_angle2(val)

angle_value = 0

while True:
    if button1.value() != 1:
        angle_value += 10
        
    if button2.value() != 1:
        angle_value -= 10
        
    angle_value = min(max(angle_value,0),180)
        
    set_angle1(angle_value)
    set_angle2(180-angle_value)
    print(angle_value)
    sleep(0.25)