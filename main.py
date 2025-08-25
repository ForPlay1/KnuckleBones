import pygame
import random

class Board:
    def __init__(self):
        self.col1 = []
        self.col2 = []
        self.col3 = []
        self.sum1 = 0
        self.sum2 = 0
        self.sum3 = 0
    
    def recalc(self):
        self.sum1 = sum(i*self.col1.count(i) for i in self.col1)
        self.sum2 = sum(i*self.col2.count(i) for i in self.col2)
        self.sum3 = sum(i*self.col3.count(i) for i in self.col3)
        

boards = [Board(), Board()]
tecPlayer = random.randint(0, 1)
tecNumber = random.randint(1, 6)

WIDTH = 1920  # ширина игрового окна
HEIGHT = 1080 # высота игрового окна
FPS = 30 # частота кадров в секунду
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
font = pygame.font.SysFont("Comic Sans MS", 80)
fontmicro = pygame.font.SysFont("Comic Sans MS", 40)
pygame.display.set_caption("KnuckleBones")
clock = pygame.time.Clock()
running = True
win = False
while running:
    clock.tick(FPS)
    screen.fill((0, 0, 0))
    for i in range(len(boards)):
        if len(boards[i].col1) + len(boards[i].col2) + len(boards[i].col3) == 9:
            win = True
    for i in range(0, 596, 595):
        for column in range(3):
            for line in range(3):
                for side in range(2):
                    pygame.draw.line(screen, (255, 255, 255), (757+135*side+135*column, 40+135*line+i), (757+135*side+135*column, 175+135*line+i), 2) # Вертикально
                    pygame.draw.line(screen, (255, 255, 255), (757+135*column, 40+135*side+135*line+i), (892+135*column, 40+135*side+135*line+i), 2) # Горизонтально
    
    # 1 Player
    pygame.draw.line(screen, (255, 255, 255), (607, 762), (607, 912), 2)
    pygame.draw.line(screen, (255, 255, 255), (607, 762), (757, 762), 2)
    pygame.draw.line(screen, (255, 255, 255), (607, 912), (757, 912), 2)
    
    # 2 Player
    pygame.draw.line(screen, (255, 255, 255), (1162, 167), (1312, 167), 2)
    pygame.draw.line(screen, (255, 255, 255), (1312, 167), (1312, 317), 2)
    pygame.draw.line(screen, (255, 255, 255), (1162, 317), (1312, 317), 2)

    # Numbers Player 0
    for i in range(len(boards[0].col1)):
        screen.blit(font.render(str(boards[0].col1[i]), False, (255, 255, 255)), (800, 650+135*i))
    for i in range(len(boards[0].col2)):
        screen.blit(font.render(str(boards[0].col2[i]), False, (255, 255, 255)), (935, 650+135*i))
    for i in range(len(boards[0].col3)):
        screen.blit(font.render(str(boards[0].col3[i]), False, (255, 255, 255)), (1070, 650+135*i))

    # Numbers Player 1
    for i in range(len(boards[1].col1)):
        screen.blit(font.render(str(boards[1].col1[i]), False, (255, 255, 255)), (800, 320-135*i))
    for i in range(len(boards[1].col2)):
        screen.blit(font.render(str(boards[1].col2[i]), False, (255, 255, 255)), (935, 320-135*i))
    for i in range(len(boards[1].col3)):
        screen.blit(font.render(str(boards[1].col3[i]), False, (255, 255, 255)), (1070, 320-135*i))

    # Scores Player 0
    screen.blit(fontmicro.render(str(boards[0].sum1), False, (255, 255, 255)), (810, 580))
    screen.blit(fontmicro.render(str(boards[0].sum2), False, (255, 255, 255)), (945, 580))
    screen.blit(fontmicro.render(str(boards[0].sum3), False, (255, 255, 255)), (1080, 580))
    screen.blit(fontmicro.render(str(boards[0].sum1+boards[0].sum2+boards[0].sum3), False, (255, 255, 255)), (1175, 810))
    
    # Scores Player 1
    screen.blit(fontmicro.render(str(boards[1].sum1), False, (255, 255, 255)), (810, 440))
    screen.blit(fontmicro.render(str(boards[1].sum2), False, (255, 255, 255)), (945, 440))
    screen.blit(fontmicro.render(str(boards[1].sum3), False, (255, 255, 255)), (1080, 440))
    screen.blit(fontmicro.render(str(boards[1].sum1+boards[1].sum2+boards[1].sum3), False, (255, 255, 255)), (695, 205))
    
    if tecPlayer:
        screen.blit(font.render(str(tecNumber), False, (255, 255, 255)), (1220, 185))
    else:
        screen.blit(font.render(str(tecNumber), False, (255, 255, 255)), (655, 780))    
    
    pygame.display.flip()
    
    for event in pygame.event.get():
        # проверить закрытие окна
        if event.type == pygame.QUIT:
            running = False
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not win and 757 < pygame.mouse.get_pos()[0] < 1162:
                if pygame.mouse.get_pos()[0] < 892:
                    if len(boards[tecPlayer].col1) == 3:
                        continue
                    boards[tecPlayer].col1.append(tecNumber)
                    while tecNumber in boards[0 if tecPlayer else 1].col1:
                        boards[0 if tecPlayer else 1].col1.remove(tecNumber)
                elif pygame.mouse.get_pos()[0] < 1027:
                    if len(boards[tecPlayer].col2) == 3:
                        continue
                    boards[tecPlayer].col2.append(tecNumber)
                    while tecNumber in boards[0 if tecPlayer else 1].col2:
                        boards[0 if tecPlayer else 1].col2.remove(tecNumber)
                else:
                    if len(boards[tecPlayer].col3) == 3:
                        continue
                    boards[tecPlayer].col3.append(tecNumber)
                    while tecNumber in boards[0 if tecPlayer else 1].col3:
                        boards[0 if tecPlayer else 1].col3.remove(tecNumber)
                boards[tecPlayer].recalc()
                tecPlayer = 0 if tecPlayer else 1
                boards[tecPlayer].recalc()
                tecNumber = random.randint(1, 6)
            print(pygame.mouse.get_pos())