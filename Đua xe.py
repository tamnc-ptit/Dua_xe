import pygame
from pygame.locals import *
import random
import os

pygame.init()
# Tệp lưu điểm
SCORE_FILE = "scores.txt"

#nhập chiều rộng và chiều cao của cửa sổ game
width = 500  #chiều rộng
height = 500  #chiều cao
screen_size = (width,height)
pygame.display.set_caption("CAR GAME") #đặt tên game
screen = pygame.display.set_mode(screen_size) #đặt cửa sổ game

#màu nền
gray = (100,100,100)
green = (76,208,56)
yellow = (255,232,0)
red = (200,0,0)
white = (255,255,255)
maudong = (135,206,250)
red_purple = (199,21,133)
black = (0,0,0)
aqua = (0,255,255)
yellow_orange = (255,215,0)

colors = [green, maudong, black,yellow_orange]

#khởi tạo biến
gameover = False
gamestart = False
speed = 2
score = 0
hight_score = 0
font = pygame.font.Font(pygame.font.get_default_font(),16)

#đường xe chạy
road_width = 300

#biên đường
bien_rong = 10 
bien_cao = 50 

#làn đường
lan_trai = 150 
lan_giua = 250 
lan_phai = 350 
landuong = [lan_trai,lan_giua,lan_phai] 
lan_y = 0 

#đường xe chạy và biên đường
duong = (100,0,road_width,height) 
bienduong_trai = (95,0,bien_rong,height) 
bienduong_phai = (395,0,bien_rong,height) 

#vị trí ban đầu của xe người chơi
player_x = 250
player_y = 400

# Hàm đọc điểm từ tệp
def load_scores():
    if not os.path.exists(SCORE_FILE):
        return []
    with open(SCORE_FILE, "r") as file:
        scores = [line.strip().split(",") for line in file.readlines()]
        return sorted(scores, key=lambda x: int(x[1]), reverse=True)[:5]  # Chỉ lấy top 5
pygame.mixer.init()
# Hàm lưu điểm vào tệp
def luudiem(name, new_score):
    scores = load_scores()
    scores.append((name, str(new_score)))
    scores = sorted(scores, key=lambda x: int(x[1]), reverse=True)[:5]  # Giữ top 5
    with open(SCORE_FILE, "w") as file:
        for name, score in scores:
            file.write(f"{name},{score}\n")

# Hiển thị bảng xếp hạng
def bangxephang():
    scores = load_scores()
    screen.fill(yellow_orange)
    title = font.render("*___Rankings___*", True,red_purple)
    screen.blit(title, (width // 2 - title.get_width() // 2, 50))
    for i, (name, score) in enumerate(scores):
        score_text = font.render(f"{i + 1}. {name} - {score}", True, red)
        screen.blit(score_text, (width // 2 - score_text.get_width() // 2, 100 + i * 40))
    pygame.display.flip()
    pygame.time.wait(2000)  # Hiển thị trong 2 giây
# Tải hình nền
background_image = pygame.image.load('images/nen.png')

# Hàm hiển thị hình nền
def ve_nen():
    screen.blit(pygame.transform.scale(background_image, (width, height)), (0, 0))

# Hàm nhập tên (cập nhật thêm hình nền)
def nhapten():
    name = ""
    input_active = True
    while input_active:
        ve_nen()  # Vẽ hình nền
        prompt = font.render("Enter your name: ", True, red)
        name_text = font.render(name, True, red)
        screen.blit(prompt, (width // 2 - prompt.get_width() // 2, 100))
        screen.blit(name_text, (width // 2 - name_text.get_width() // 2, 125))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name:
                    input_active = False
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif len(name) < 10:
                    name += event.unicode
    return name

# Hàm chọn avatar
def chonavata():
    avatars = ['jack.jpg', 'dophuqui.jpg', 'SuperIdol.webp']  # Thêm đường dẫn ảnh avatar
    avatar_images = [pygame.image.load(f'images/{img}') for img in avatars]
    chon = 0
    chon_avatar = True
    current_music = None
    while chon_avatar:
        ve_nen()  # Vẽ hình nền
        title = font.render("Choose your avatar: ", True, red)
        screen.blit(title, (width // 2 - title.get_width() // 2, 50))
        gap = 10
        avatar_size = 120
        background_music_files = [
            "audio/thienlyoi.mp3",  
            "audio/pickleball.mp3", 
            "audio/superidol.mp3",  
        
        ]
        def play_background_music(index):
            nonlocal current_music
            if current_music != background_music_files[index]:
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.stop()  # Dừng âm thanh nếu đang phát

            # Kiểm tra nếu file âm thanh tồn tại và phát nó
                if os.path.exists(background_music_files[index]):
                    pygame.mixer.music.load(background_music_files[index])
                    pygame.mixer.music.play(-1)  # Chơi lặp lại (-1: vô hạn)
                current_music = background_music_files[index]    

    
        

        gap = 10  # Khoảng cách giữa các hình ảnh
        avatar_size = 120  # Kích thước mới của avatar

        for i, avatar in enumerate(avatar_images):
            # Thay đổi kích thước hình ảnh
            scaled_avatar = pygame.transform.scale(avatar, (avatar_size, avatar_size))
            
            # Cập nhật x để có khoảng cách giữa các hình ảnh
            x = width // 2 - (len(avatar_images) * avatar_size + (len(avatar_images) - 1) * gap) // 2 + i * (avatar_size + gap)
            
            y = 150
            screen.blit(scaled_avatar, (x, y))
            
            # Nếu người chơi chọn avatar này, đổi nhạc nền
            if i == chon:
                play_background_music(i)  # Đổi âm thanh nền theo avatar chọn
                
                pygame.draw.rect(screen, red, (x - 5, y - 5, avatar_size + 10, avatar_size + 10), 3)

                
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_LEFT and chon > 0:
                    chon -= 1
                if event.key == K_RIGHT and chon < len(avatar_images) - 1:
                    chon += 1
                if event.key == K_RETURN:
                    chon_avatar = False

    return avatar_images[chon]

# Lấy tên người chơi,avatar
player_name = nhapten()
player_avatar = chonavata()
def chonxe():
    chon = 0
    chon_xe = True
    while chon_xe:
        screen.fill(aqua)
        title = font.render("Choose your car:", True, red_purple)
        screen.blit(title, (width // 2 - title.get_width() // 2, 50))
        
        for i, image in enumerate(vehicle_image):
            scaled_image = pygame.transform.scale(image, (60, 120))
            x = width // 2 - (len(vehicle_image) * 70 // 2) + i * 70
            y = 150
            screen.blit(scaled_image, (x, y))
            if i == chon:
                pygame.draw.rect(screen, red, (x - 5, y - 5, 70, 130), 3)
        
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
            if event.type == KEYDOWN:
                if event.key == K_LEFT and chon > 0:
                    chon -= 1
                if event.key == K_RIGHT and chon < len(vehicle_image) - 1:
                    chon += 1
                if event.key == K_RETURN:
                    chon_xe = False

    return vehicle_image[chon]

#đối tượng xe lưu thông
# nó sẽ chứa các hình và chỉnh xe theo cửa sổ game
class Vehicle(pygame.sprite.Sprite): # sprite là 1 lớp đối tượng đồ họa (hình ảnh)
    def __init__( self, image , x , y ): # image : hình ảnh
        pygame.sprite.Sprite.__init__(self)
        # pygame.sprite.Sprite.__init__(self): Gọi phương thức khởi tạo của lớp cha Sprite trong thư viện pygame để thiết lập các thuộc tính cơ bản cho một sprite (đối tượng đồ họa di chuyển được).
        #Tự động chỉnh xe theo cửa sổ game
        image_scale = 45 / image.get_rect().width
        # image_scale:Tỷ lệ thay đổi kích thước, đảm bảo chiều rộng của hình ảnh được chuẩn hóa về 45 pixel.
        # Công thức: 45 / image.get_rect().width.
        new_width = image.get_rect().width * image_scale
        new_heigh = image.get_rect().height * image_scale
        #image.get_rect():Trả về một đối tượng Rect bao quanh hình ảnh (image) để lấy thông tin về kích thước (chiều rộng và chiều cao).
        self.image = pygame.transform.scale(image,(new_width,new_heigh)) # pygame.transform.scale(...) : thay đổi kích thước theo độ phân giải mới
        self.rect = self.image.get_rect()
        # self.rect = self.image.get_rect():Cập nhật Rect (vùng bao quanh) cho hình ảnh đã được thay đổi kích thước.
        self.rect.center = [x,y]
        #Đặt tâm của hình ảnh vào vị trí (x, y) trên màn hình.
        
#đối tượng xe người chơi
class Player_vehicle(Vehicle):
    def __init__(self, x, y, image):
        super().__init__(image, x, y)
        # self.image , self.rect , self.rect.center
        #Gọi phương thức khởi tạo của lớp cha (Vehicle) để tái sử dụng logic của lớp cha.
        #Thiết lập hình ảnh, vị trí, và các thuộc tính khác như một phương tiện bình thường.

#tạo nhóm các xe
player_gr = pygame.sprite.Group()
vehicle_gr = pygame.sprite.Group()

#thêm các xe lưu thông
image_name = ['pickup_truck.png','semi_trailer.png','taxi.png','van.png','McLaren.png','car.png']
vehicle_image = []
for name in image_name:
    image = pygame.image.load('images/' + name) 
    vehicle_image.append(image) # để tí random xe chạy

# Chọn xe
xe_nguoi_choi = chonxe()

#tạo xe người chơi
player = Player_vehicle(player_x, player_y, xe_nguoi_choi) # biến player sẽ lấy từ class PlayVehicle với tọa độ player_x ,player_y và lấy hình chiếc xe rồi thêm vào cái player_gr
player_gr.add(player)

#thêm hiệu ứng va chạm
crash = pygame.image.load('images/crash.png')
crash_rect = crash.get_rect()

# Thêm âm thanh
crash_sound = pygame.mixer.Sound("audio/crash.mp3")  # Âm thanh va chạm

#vòng lặp xử lý game và cài đặt fps
clock = pygame.time.Clock()
fps = 120
running = True
while running:
    
    clock.tick(fps) #chỉnh fps
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

         # Điều khiển xe
        if event.type == KEYDOWN:
            if event.key == K_p and not gamestart:
                # Bắt đầu game khi ấn phím P
                gamestart = True
            if event.key == K_q and not gamestart:
                running = False
            
            if gamestart:
                if event.key == K_LEFT and player.rect.center[0] > lan_trai:
                    player.rect.x -= 100
                if event.key == K_RIGHT and player.rect.center[0] < lan_phai:
                    player.rect.x += 100
        
        #kiểm tra va chạm khi điều khiển xe
        for vehicle in vehicle_gr:
            if pygame.sprite.collide_rect(player,vehicle):
                gameover = True
    
    #kiểm tra va chạm khi xe đứng im
    if pygame.sprite.spritecollide(player,vehicle_gr,True):
        gameover = True
        crash_rect.center = [player.rect.center[0],player.rect.top]

   
    #vẽ địa hình
    color_index = (score // 10) % (len(colors) * 2)  # Tính chỉ số dựa trên số điểm
    color_index = color_index if color_index < len(colors) else len(colors) - (color_index % len(colors)) - 1
    screen.fill(colors[color_index])
    
    #vẽ đường xe chạy
    pygame.draw.rect(screen,gray,duong)
    
    #vẽ biên đường
    pygame.draw.rect(screen,yellow,bienduong_trai)
    pygame.draw.rect(screen,yellow,bienduong_phai)
    
    #vẽ vạch phân làn
    lan_y += speed * 2
    if lan_y >= bien_cao * 2:
        lan_y = 0
    for y in range(bien_cao * - 2,height , bien_cao * 2):
        pygame.draw.rect(screen,white,(lan_trai + 45, y + lan_y , bien_rong , bien_cao))
        pygame.draw.rect(screen,white,(lan_phai - 45, y + lan_y , bien_rong , bien_cao))
    
    #vẽ xe người chơi 
    player_gr.draw(screen) # vẽ lên màn hình
    
    #đưa ra thông báo bắt đầu
    if gamestart == False:
        pygame.draw.rect(screen,red,(0,50,width,100))
        font_st = pygame.font.Font(pygame.font.get_default_font(),16)
        font_stq = pygame.font.Font(pygame.font.get_default_font(),16)
        text_st = font_st.render(f'Press P to start playing!', True , white)
        text_stq = font_stq.render(f'Press Q to exit the game!', True , white)
        text_st_rect = text_st.get_rect()
        text_stq_rect = text_st.get_rect()
        text_st_rect.center = (width/2,90)
        screen.blit(text_st,text_st_rect)
        text_stq_rect.center = (width/2,110)
        screen.blit(text_stq,text_stq_rect)

    #vẽ phương tiện giao thông
    if gamestart == True :
        if len(vehicle_gr) < 3:
            add_vehicle = True # đk thêm phượng tiện giao thông
            for vehicle in vehicle_gr:
                if vehicle.rect.top < vehicle.rect.height * 1.5 :
                    # vehicle.rect.top : vị trí tọa độ y của đỉnh trên cùng của hình chữ nhật bao quanh phương tiện giao thông
                    # vehicle.rect.height: giá trị này là 1.5 lần chiều cao của hình chữ nhật bao quanh phương tiện dung làm mốc so sánh
                    # nếu cái phía trên của phương tiện giao thông nhỏ hơn cái chiều cao * 1.5 thì k cho thêm xe vào nx
                    add_vehicle = False
            if add_vehicle:
                lane = random.choice(landuong) # chọn ngẫu nhiên 1 đg
                image = random.choice(vehicle_image) # chọn ngẫu nhiên 1 phương tiện giao thông
                vehicle = Vehicle(image, lane , height // -2) # height // -2 : xác định vị trí y ban đầu của phương tiện ( nằm ngoài màn hình phía trên )
                vehicle_gr.add(vehicle) # đưa phương tiện mới vào danh sách các phương tiên cần đc hiển thị và xử lí trong trò chơi

    #cho xe lưu thông chạy
    for vehicle in vehicle_gr:
        vehicle.rect.y += speed
        
        #xóa xe khi đi hết màn hình
        if vehicle.rect.top >= height:
            vehicle.kill()
            score += 1
            
            #tăng độ khó
            if score > 0 and score % 5 == 0 and score < 40:
                speed += 0.5
    
    #vẽ xe đang lưu thông
    vehicle_gr.draw(screen)
    
    #hiển thị điểm
    if gamestart == True :
        font_sc = pygame.font.Font(pygame.font.get_default_font(),16)
        text_sc = font_sc.render(f'Score: {str(score)}' , True , white)
        text_sc_rect = text_sc.get_rect()
        text_sc_rect.center = (50,40)
        screen.blit(text_sc,text_sc_rect)
    

    #xử lý va chạm
    if gameover:
        screen.blit(crash,crash_rect)
        pygame.display.update()
        crash_sound.play()  # Phát âm thanh va chạm
        pygame.time.wait(2000)
        luudiem(player_name, score)
        bangxephang()

        pygame.draw.rect(screen,red,(0,360,width,100))
        if hight_score < score:
            hight_score = score

        #đưa ra thông báo    
        font = pygame.font.Font(pygame.font.get_default_font(),16)
        text = font.render(f'Game Over ! Play again? (Y / N)', True , white)
        text_rect = text.get_rect()
        text_rect.center = (width/2,400)
        screen.blit(text,text_rect)
        
        #hiển thị điểm cao nhất
        font_hsc = pygame.font.Font(pygame.font.get_default_font(),16)
        text_hsc = font_hsc.render(f'High Score: {str(hight_score)}' , True , white)
        text_hsc_rect = text_hsc.get_rect()
        text_hsc_rect.center = (250,420)
        screen.blit(text_hsc,text_hsc_rect)
    # Xác định vị trí
    avatar_size = 30  # Kích thước avatar
    avatar_x = 10  # Cách lề trái 10px
    avatar_y = height - avatar_size - 10  # Cách lề dưới 10px

    text_x = avatar_x + avatar_size + 10  # Tên nằm bên phải avatar
    text_y = height - avatar_size // 2 - 10  # Căn giữa với avatar theo chiều dọc

# Hiển thị avatar
    scaled_avatar = pygame.transform.scale(player_avatar, (avatar_size, avatar_size))  # Kích thước avatar
    screen.blit(scaled_avatar, (avatar_x, avatar_y))

# Hiển thị tên
    text_name = font.render(player_name, True, (255, 255, 255))  # Màu chữ trắng
    screen.blit(text_name, (text_x, text_y))  # Vẽ tên bên cạnh avatar  
    pygame.display.update()
    while gameover :
        clock.tick(fps)
        for event in pygame.event.get():
            if event.type == QUIT:
                gameover = False
                running = False

            if event.type == KEYDOWN :
                if event.key == K_y:
                    #reset lại game
                    pygame.mixer.music.stop()
                    player_name = nhapten()
                    player_avatar = chonavata()
                    gameover = False
                    score = 0
                    speed = 2
                    vehicle_gr.empty()
                    player.rect.center = [player_x,player_y]
                elif event.key == K_n :
                    #thoát game
                    gameover = False
                    running = False

pygame.quit()