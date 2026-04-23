# import thu vien
import pygame
pygame.init()
clock = pygame.time.Clock()
# Tieu de va icon
icon = pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\assets\dinosaur.png")
pygame.display.set_caption("Dino game")
icon = pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\assets\dinosaur.png")
pygame.display.set_icon(icon)
# cua so game
screen = pygame.display.set_mode((600,300))
# load hinh anh
bg = pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\assets\background.jpg")
tree = pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\assets\tree.png")
dino = pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\assets\dinosaur.png")
# load am thanh
sound1 = pygame.mixer.Sound(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\sound\tick.wav")
sound2 = pygame.mixer.Sound(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\sound\te.wav")
# khoi tao gia tri ban dau
score,hscore = 0,0
bg_x,bg_y = 0,0
tree_x , tree_y = 550,230
dino_x,dino_y=0,230
x_def=5 # toc do chay cua tree
y_def = 7 # toc do roi dino
jump = False
gameplay=True
# ham check kiem tra va cham
def check_vc():
    if dino_hcn.colliderect(tree_hcn):
        pygame.mixer.Sound.play(sound2)
        return False
    else :
        return True
# dua score vao man hinh game
game_font = pygame.font.Font(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\dino\dino\04B_19.TTF",20)
def score_view():
    if gameplay:
        score_txt = game_font.render(f"Score:{int(score)}",True,(255,0,0))
        screen.blit(score_txt,(250,50))
        hscore_txt = game_font.render(f"Hscore:{int(hscore)}", True, (255, 0, 0))
        screen.blit(hscore_txt, (350, 50))
    else :
        score_txt = game_font.render(f"Score:{int(score)}", True, (255, 0, 0))
        screen.blit(score_txt, (250, 50))
        over_txt = game_font.render(f"Game over", True, (255, 0, 0))
        screen.blit(over_txt, (250, 200))
# vong lap xu li game
running = True
while running:
    # chinh FPS
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE and gameplay:
                if dino_y == 230:
                    jump = True
                    pygame.mixer.Sound.play(sound1)
            if event.key == pygame.K_SPACE and gameplay == False :
                gameplay = True
    if gameplay :
        # ve bg
        bg_hcn = screen.blit(bg,(bg_x,bg_y))
        bg2_hcn = screen.blit(bg, (bg_x+600, bg_y))
        bg_x -=x_def
        if bg_x == -600 : bg_x = 0
        tree_x -= x_def
        if tree_x == -20 : tree_x=550
        # ve tree
        tree_hcn=screen.blit(tree,(tree_x,tree_y))
        # ve dino
        dino_hcn=screen.blit(dino,(dino_x,dino_y))
        if dino_y >= 80 and jump:
            dino_y -= y_def
        else :
            jump = False
        if dino_y < 230 and jump == False:
            dino_y += y_def
        score += 0.01
        if hscore<score: hscore = score
        gameplay=check_vc()
        score_view()
    else:
        # reset game
        bg_x, bg_y = 0,0
        tree_x, tree_y = 550, 230
        dino_x, dino_y = 0, 230
        bg_hcn = screen.blit(bg, (bg_x, bg_y))
        tree_hcn = screen.blit(tree, (tree_x, tree_y))
        dino_hcn = screen.blit(dino, (dino_x, dino_y))
        score = 0
        score_view()
    pygame.display.update()