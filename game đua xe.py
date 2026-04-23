# Thu vien
import pygame
from pygame.locals import *
import random
pygame.init()
# Tệp lưu điểm
SCORE_FILE = "scores.txt"
# nhap ten

# màu nền
gray = (100,100,100)
green = (76,208,56)
yellow = (255,232,0)
red = (200,0,0)
white = ( 255,255,255)

# Tạo cửa sổ game
width = 500 # chiều rộng
height = 700 # chiều cao
screen_size=(width,height)
screen=pygame.display.set_mode(screen_size) # tạo cửa sổ game với size vừa cho
pygame.display.set_caption("Game dua xe") # tên game

# Khoi tao bien
gameover = False
speed=2  # tốc độ
score =0 # điểm

# duong xe chay
road_width = 300 # mặt đường màu xám
street_width = 10 # chiều rộng đường ( vạch kẻ đường và lề dường )
street_height= 50 # chiều cao đường ( vạch kẻ đường )
# lane duong
lane_left=150 # vị trí vạch kẻ đường bên trái ( truc hoanh)
lane_center=250
lane_right=350 # vị trí vạch kẻ đường bên phải  ( truc hoanh )
lanes=[lane_left,lane_center,lane_right] # list đường
lane_move_y=0# tốc độ cho xe nhanh dần khi đạt mốc score
# road va edge
road = (100,0,road_width,height) # ( x,y,rong ,dai) # vị trí cả mặt đường màu xám
left_edge=(95,0,street_width,height)#vị trí biên đường bên trái
right_edge=(395,0,street_width,height)# vị trí biên đường bên phải
# vị trí bắt đầu của xe
player_x = 250
player_y=500
# đối tượng xe lưu thông  (vehicle) va căn chỉnh hình
class Vehicle(pygame.sprite.Sprite):
    def __init__(self,image,x,y):
        pygame.sprite.Sprite.__init__(self)
        # scale images thay đổi tỉ lệ của hình
        image_scale = 45 / image.get_rect().width
        new_width = image.get_rect().width * image_scale
        new_height = image.get_rect().height * image_scale
        self.image = pygame.transform.scale(image,(new_width,new_height))
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]
# xe của người chơi
class PlayerVehicle(Vehicle):
    def __init__(self,x,y):
        image=pygame.image.load(r"C:\Users\admin\PycharmProjects\pythonProject\pygame\car-game\car-game\images\car.png")
        super().__init__(image,x,y)
# sprite groups
player_group = pygame.sprite.Group()
Vehicle_group = pygame.sprite.Group()
# tạo xe người chơi
player = PlayerVehicle(player_x,player_y)
player_group.add(player)
# load xe lưu thông và cho vào list Vehicle_images[]
image_name=['pickup_truck.png','semi_trailer.png','taxi.png','van.png']
Vehicle_images=[]
for name in image_name:
    image=pygame.image.load("car-game/car-game/images/"+name)
    Vehicle_images.append(image)
# load hình va chạm
crash = pygame.image.load("car-game/car-game/images/crash.png")
crash_rect = crash.get_rect()
# cài đặt fps
clock=pygame.time.Clock()
fps=120 #tốc độ lùi vạch kẻ đường
# vòng lặp game
running = True
while running :
    # chinh frame hinh tren giay
    clock.tick(fps)
    for event in pygame.event.get():
        if event.type==QUIT:
            running = False
        # dieu khien xe
        if event.type==KEYDOWN:
            if event.key==K_LEFT and player.rect.center[0]>lane_left:
                player.rect.x -= 100
            if event.key==K_RIGHT and player.rect.center[0]<lane_right:
                player.rect.x += 100
        # kiem tra va cham (khi dieu khien)
        for verhicle in Vehicle_group:
            if pygame.sprite.collide_rect(player,vehicle):# collide_rect là hàm kiểm tra va chạm
                gameover = True
    # check va cham khi xe dung im
    if pygame.sprite.spritecollide(player,Vehicle_group,True):
        gameover = True
        crash_rect.center=[player.rect.center[0],player.rect.top] # hieu ung no ngay truoc dau xe nguoi choi
    # Ve nen co ( mau xanh ) dung cau lenh fill() dung de do mau
    screen.fill(green)
    # ve road ( duong)
    pygame.draw.rect(screen,gray,road) # dung draw de ve tren nen co (screen.fill(green))
    # ve edge _ bien duong
    pygame.draw.rect(screen, yellow, left_edge)
    pygame.draw.rect(screen, yellow, right_edge)
    # ve vach phan chia lan duong
    lane_move_y+=speed*2
    if lane_move_y >= street_height * 2:
        lane_move_y = 0
    for y in range(street_height*(-2),height,street_height*2):
        pygame.draw.rect(screen,white,(lane_left+45,y+lane_move_y,street_width,street_height))
        pygame.draw.rect(screen, white, (lane_right-45, y + lane_move_y, street_width, street_height))
    # vẽ xe player
    player_group.draw(screen)
    # ve phuong tien giao thong
    if len(Vehicle_group) < 2:
        add_verhicle =True # them xe vao
        for verhicle in Vehicle_group:
            if verhicle.rect.top < verhicle.rect.height*1.5: # neu xe o phia tren thi khong cho xe them vao nx
                add_verhicle= False
        if add_verhicle:
            lane = random.choice(lanes) # chon ngau nhien 1 duong
            image=random.choice(Vehicle_images) # chon ngau nhien 1 xe
            verhicle = Vehicle(image,lane,height/-2)
            Vehicle_group.add(verhicle)
    # cho phuong tien chay
    for vehicle in Vehicle_group:
        vehicle.rect.y += speed

        # remove verhicle
        if vehicle.rect.top >= height :
            vehicle.kill() # kill loai phuong tien khi xe player vuot qua
            score += 1
            # tăng tốc độ chạy của xe người chơi sau khi người chơi đạt được 5 điểm/lần
            if  0 <score < 40 and score % 2 == 0 :
                speed += 2
    # ve nhom xe luu thong
    Vehicle_group.draw(screen)
    # hien thi diem
    font=pygame.font.Font(pygame.font.get_default_font(),16)
    text = font.render(f'Score:{score}',True,white)  # True de ve len man hinh
    text_rect=text.get_rect()
    text_rect.center=(50,40)
    screen.blit(text,text_rect)
    if gameover:
        screen.blit(crash,crash_rect)

        pygame.draw.rect(screen,red,(0,50,width,100))
        font = pygame.font.Font(pygame.font.get_default_font(), 16)
        text = font.render(f'Game over! Play again? ( Y/ N )', True, white)  # True de ve len man hinh
        text_rect = text.get_rect()
        text_rect.center = (width/2, 100)
        screen.blit(text, text_rect)

    pygame.display.update()
    while gameover:
        clock.tick(fps)
        for event in pygame.event.get():
            if event.type == QUIT:
                gameover = False
                running= False
            if event.type == KEYDOWN:
                if event.key == K_y:
                    # reset game
                    gameover=False
                    score = 0
                    speed = 2
                    Vehicle_group.empty() # empty() lam trống list
                    player.rect.center = [player_x,player_y]
                elif event.key == K_n:
                    gameover = False
                    running = False

pygame.quit()