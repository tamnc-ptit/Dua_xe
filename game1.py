import pygame
pygame.init()
#Các biến khởi tạo trong game
p=0.03  # Trọng lực
bird_y = 0 # Tọa độ y của bird
game_play=True
# Score
score=0 # Khởi tạo điểm
hscore=0
game_font=pygame.font.Font(r"C:\Users\admin\PycharmProjects\pythonProject\game1\04B_19.TTF",40)
def score_view():
    if game_play:
        score_f=game_font.render(f'Score:{int(score)}',True,(255,255,255))
        score_hcn=score_f.get_rect(center=(200,100))
        screen.blit(score_f,score_hcn)
    else:#  điểm chs hiện tại của người chs
        score_f=game_font.render(f'Score:{int(score)}',True,(255,255,255))
        score_hcn=score_f.get_rect(center=(200,100))
        screen.blit(score_f,score_hcn)
# hscore : là lưu điểm cao nhất người chs đạt đc
        hscore_f = game_font.render(f'Hight Score:{int(hscore)}', True, (255, 255, 255))
        hscore_hcn = hscore_f.get_rect(center=(200, 50))
        screen.blit(hscore_f, hscore_hcn)
# Tiêu đề và icon game ( cho r đằng trước để không ảnh hưởng "\...")
pygame.display.set_caption("game1")
icon=pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\game1\assets\yellowbird-downflap.png")
# Thêm background cho game
bg=pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\game1\assets\background-night.png")
bg = pygame.transform.scale2x(bg)
fl=pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\game1\assets\floor.png")
fl = pygame.transform.scale2x(fl)
fl_x=0
bird=pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\game1\assets\yellowbird-midflap.png")
bird = pygame.transform.scale2x(bird)
bird_hcn= bird.get_rect(center=(100,386))
# Màn hình kết thúc
screen_kt=pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\game1\assets\message.png")
screen_kt = pygame.transform.scale2x(screen_kt)
screen_kt_hcn= bird.get_rect(center=(100,150))
pygame.display.set_icon(icon)
# Cửa sổ game
screen = pygame.display.set_mode((432,768))
# Đưa bird vào
# Hàm check va chạm
def check_vc():
    if bird_hcn.bottom>=668 or bird_hcn.top<=-75:
        return False
    else:
        return True
# Vòng lặp xử lí game
running = True
while running :
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE and game_play:
                bird_y=-2.5
            if event.key==pygame.K_SPACE and game_play==False:
                game_play=True
                bird_y=0
                bird_hcn.center=(100,386)
                score=0
    screen.blit(bg,(0,0))
    fl_x-=1
    screen.blit(fl,(fl_x,600))
    screen.blit(fl,(fl_x+432,600))
    if fl_x == -432:
        fl_x=0
    if game_play :
        screen.blit(bird,bird_hcn)
        bird_y += p
        bird_hcn.centery += bird_y # centery là ở giữa hcn nma tụt xuống theo chiều y
        score+=0.01
        if score>hscore:hscore=score
        score_view()
        game_play=check_vc()
    else:
        screen.blit(screen_kt, screen_kt_hcn)
        score_view()
    pygame.display.update()