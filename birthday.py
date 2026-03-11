import pygame
import sys
import random

# --- INITIALIZATION ---
pygame.init()
WIDTH, HEIGHT = 900, 600 # Widened the screen to fit the full text
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("20th Birthday Surprise")

# Colors
SKY_BLUE = (224, 247, 250)
CAKE_CREAM = (255, 249, 196) 
FROSTING_PINK = (248, 187, 208) 
GOLD = (255, 213, 79)
TEXT_GRAY = (78, 52, 46) 
WHITE = (255, 255, 255)
HEART_RED = (255, 80, 120)

# Fonts - Using 'Arial' as a fallback to ensure 'h' doesn't disappear
font_lg = pygame.font.SysFont("arial", 60, bold=True)
font_md = pygame.font.SysFont("arial", 35)
font_sm = pygame.font.SysFont("arial", 22, italic=True)

# States
STATE_COUNTDOWN = 0
STATE_LOADING = 1
STATE_START_SCREEN = 2
STATE_CUT_CAKE = 3
STATE_CELEBRATION = 4
current_state = STATE_COUNTDOWN

# Variables
start_ticks = pygame.time.get_ticks()
button_rect = pygame.Rect(WIDTH//2 - 125, 400, 250, 60)
cut_paths = []
sparks = []
swipe_amount = 0

def draw_cake(x, y, scale=1.0):
    # Plate
    pygame.draw.ellipse(screen, (230, 230, 230), (x - (120*scale), y + (80*scale), 240*scale, 60*scale))
    # Cake Body
    pygame.draw.rect(screen, CAKE_CREAM, (x - (80*scale), y, 160*scale, 100*scale), border_bottom_left_radius=10, border_bottom_right_radius=10)
    pygame.draw.ellipse(screen, FROSTING_PINK, (x - (80*scale), y - (20*scale), 160*scale, 50*scale))
    # Candle
    pygame.draw.rect(screen, (255, 255, 255), (x - (3*scale), y - (50*scale), 6*scale, 30*scale))
    pygame.draw.circle(screen, (255, 167, 38), (int(x), int(y - 55*scale)), int(8*scale)) 

def create_cracker_spark(pos, color=GOLD):
    for _ in range(12):
        sparks.append({
            "pos": [pos[0], pos[1]],
            "vel": [random.uniform(-5, 5), random.uniform(-5, 5)],
            "life": 255,
            "color": color
        })

# --- MAIN LOOP ---
clock = pygame.time.Clock()
while True:
    screen.fill(SKY_BLUE)
    mx, my = pygame.mouse.get_pos()
    now = pygame.time.get_ticks()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if current_state == STATE_START_SCREEN and button_rect.collidepoint(mx, my):
                current_state = STATE_CUT_CAKE

    # --- STATE LOGIC ---

    if current_state == STATE_COUNTDOWN:
        seconds = (now - start_ticks) // 1000
        val = 10 - seconds
        if val > 0:
            txt = font_lg.render(str(val), True, TEXT_GRAY)
            screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 - 50))
        else:
            current_state = STATE_LOADING
            start_ticks = now

    elif current_state == STATE_LOADING:
        txt = font_md.render("Loading your birthday surprise...", True, TEXT_GRAY)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 - 20))
        progress = (now - start_ticks) / 2000
        pygame.draw.rect(screen, WHITE, (WIDTH//2 - 150, 350, 300, 10), 2)
        pygame.draw.rect(screen, FROSTING_PINK, (WIDTH//2 - 150, 350, 300 * min(progress, 1), 10))
        if progress >= 1.2:
            current_state = STATE_START_SCREEN

    elif current_state == STATE_START_SCREEN:
        txt = font_md.render("my girl was born 20 years ago", True, TEXT_GRAY)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, 220))
        
        pygame.draw.rect(screen, FROSTING_PINK, button_rect, border_radius=20)
        btn_txt = font_sm.render("start the surprise", True, TEXT_GRAY)
        screen.blit(btn_txt, (button_rect.x + (button_rect.width - btn_txt.get_width())//2, button_rect.y + 18))

    elif current_state == STATE_CUT_CAKE:
        txt = font_md.render("swipe anywhere to cut the cake", True, TEXT_GRAY)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, 80))
        
        draw_cake(WIDTH//2, 300) 
        
        if pygame.mouse.get_pressed()[0]:
            cut_paths.append((mx, my))
            swipe_amount += 1 # Tracking the cutting action
        
        for p in cut_paths:
            pygame.draw.circle(screen, WHITE, p, 8)
        
        # Transition after a good amount of swiping
        if swipe_amount > 120:
            current_state = STATE_CELEBRATION

    elif current_state == STATE_CELEBRATION:
        # Full Text with Heart
        txt = font_lg.render("happy birthday my girl ! " + chr(10084), True, HEART_RED)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, 120))
        
        # Mini Cake 
        draw_cake(WIDTH//2, 400, scale=0.7) 
        
        # Crackers logic
        if random.random() < 0.1:
            create_cracker_spark((random.randint(50, WIDTH-50), random.randint(50, 350)), random.choice([GOLD, FROSTING_PINK, WHITE]))

    # --- PARTICLE PHYSICS ---
    for s in sparks[:]:
        s["pos"][0] += s["vel"][0]
        s["pos"][1] += s["vel"][1]
        s["life"] -= 6
        if s["life"] > 0:
            pygame.draw.circle(screen, s["color"], (int(s["pos"][0]), int(s["pos"][1])), 4)
        else:
            sparks.remove(s)

    pygame.display.flip()
    clock.tick(60)