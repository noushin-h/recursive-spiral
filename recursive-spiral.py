import pygame, math
pygame.init()

screen = pygame.display.set_mode((1200, 800))  
W, H = screen.get_size()

def draw(x, y, a, dp, h_v, sp):
    if dp == 0: return
    x2, y2 = x + math.cos(a) * 30, y - math.sin(a) * 30  
    c = pygame.Color(0)
    c.hsva = (h_v % 360, 80, 100)
    pygame.draw.line(screen, c, (x, y), (x2, y2), 1)
    for i in [-1, 1]:
        draw(x2, y2, a + i * sp, dp - 1, h_v + 25, sp)

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            pygame.quit()
            exit()

    screen.fill((0, 5, 10))  
    mx, my = pygame.mouse.get_pos()

    for i in range(6):
        draw(W // 2, H // 2, i * math.pi / 3, 12, my / H * 360, mx / W * math.pi)

    pygame.display.flip() 