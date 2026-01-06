import pygame
import numpy as np
import time
import os
import math
os.environ["SDL_VIDEO_CENTERED"]='1'

#pygame configurations
width,height = 1920, 1080
fps= 60
pygame.display.set_caption("Fourier series")
screen = pygame.display.set_mode((width,height))
clock = pygame.time.Clock()

#colors
white = (230, 230, 230)
black = (28, 28, 28)
gray = (100, 100, 100)
green = (54, 255, 141)
gray2 = (80, 80,100)
screen.fill(white)


def GenerateWave(data, sampleNum,):
    repetition = int(sampleNum/len(data))
    res = []
    for d in data:
        res.extend([d for i in range(repetition)])
    return np.array(res)

samplingRate = 8
frequency = 1
sampleNum = samplingRate / frequency
data = [0,0,1,0]
#res = GenerateWave([0,1], sampleNum)
Nyquist = int(samplingRate/2)
res = np.sin(np.r_[0: 2*np.pi:np.pi/4])
res = np.fft.fft(res)
oldRes = res[:]
print(Nyquist)
for magnitude, phase in zip(np.abs(res[Nyquist:]), np.angle(res[Nyquist:])):
    print(f"freq: coef: {magnitude/Nyquist} phase: {phase}")
print("DC: " + str(np.abs(res[0])/Nyquist))
for magnitude, phase in zip(np.abs(res[1:Nyquist+1]), np.angle(res[1:Nyquist+1])):
    print(f"freq: coef: {magnitude/Nyquist} phase: {phase}")

N = 0
time= 0
radius = 0
pos_x = 400
pos_y = 520
wave_list = []
offset = 300

ITERATIONS = 100
exit()
run=True
while run:
    clock.tick(fps)
    screen.fill(white)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False
    x = pos_x
    y = pos_y
    for i in range(ITERATIONS):
        old_x = x
        old_y = y

        N = i * 2 -1
        radius =  600 / (N * math.pi)
        print(res[i*2] , res[i*2+1])
        x += int( radius * math.cos(N * time * res[i*2] + res[i*2+1]))
        y += int( radius * math.sin(N * time * res[i*2] + res[i*2+1]))


        pygame.draw.circle(screen, gray, (old_x, old_y), int(radius) ,2)

        pygame.draw.line(screen, black, (old_x, old_y), (x,y) , 3)
        pygame.draw.circle(screen, green, (x,y), 5)

    wave_list.insert(0, y)
    if len(wave_list) > 1000:
        wave_list.pop()

    pygame.draw.line(screen, gray, (x,y), (pos_x+offset, wave_list[0]), 3)

    for index in range(len(wave_list)):
        pygame.draw.circle(screen, gray2, (index + pos_x + offset, wave_list[index]), 3)
    time += 0.01

    pygame.display.update()

pygame.quit()