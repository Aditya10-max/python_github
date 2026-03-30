import pygame
import random

pygame.init()

# ------------ BASIC SETUP ------------
WIDTH, HEIGHT = 600, 700
BOARD_SIZE = 600
ROWS = COLS = 3
CELL = BOARD_SIZE // 3

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")
clock = pygame.time.Clock()
FPS = 160
volume=.7

#music
file_music = r"c:\Users\ASUS\Downloads\puzzle-game-bright-casual-video-game-music-249202.mp3" # music

# Colors
BG_COLOR = (15, 15, 30)
GRID_COLOR = (0, 255, 255) # neon blue
X_COLOR = (255, 255, 255)
O_COLOR = (255, 200, 0)
TEXT_COLOR = (230, 230, 230)
BTN_COLOR = (60, 60, 100)
BTN_HOVER = (100, 100, 180)
RESET_COLOR = (255, 0, 150)

font_big = pygame.font.SysFont(None, 72)
font_mid = pygame.font.SysFont(None, 40)
font_small = pygame.font.SysFont(None, 26)

# ------------ GAME STATES ------------
MENU = 0
PLAYING_PVP = 1
PLAYING_PVC = 2
WIN_SCREEN = 3

state = MENU

# ------------ GAME VARIABLES ------------
board = [["" for _ in range(COLS)] for _ in range(ROWS)]
current_player = "X"
winner = None # "X", "O", or "Draw"

# Buttons (menu & win screen)    #x,y,width , height
button_pvp = pygame.Rect(WIDTH//2 - 150, 260, 300, 60)
button_pvc = pygame.Rect(WIDTH//2 - 150, 340, 300, 60)

button_play_again = pygame.Rect(WIDTH//2 - 130, 380, 260, 50)
button_quit = pygame.Rect(WIDTH//2 - 130, 450, 260, 50)

# ------------ FIREWORK PARTICLES ------------

class Particle:
    """Simple particle for fireworks ."""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        angle = random.uniform(0, 2 * 3.14159)  #randomly select floats 
        speed = random.uniform(2, 7)            #    ||
        self.vx = speed * pygame.math.Vector2(1, 0).rotate_rad(angle).x
        self.vy = speed * pygame.math.Vector2(1, 0).rotate_rad(angle).y

        self.color = (
            random.randint(150, 255),
            random.randint(100, 255),
            random.randint(150, 255),
        )
        self.life = random.randint(40, 80)      #randomly select floats

    def update(self):
        self.x += self.vx
        self.y += self.vy
        # gravity
        self.vy += 0.15
        self.life -= 1

    def draw(self, surf):
        if self.life > 0:
            pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), 3)

    property 
    def alive(self):
        return self.life > 0

fireworks = [] # list[Particle]


def spawn_fireworks():
    """Create a burst of particles at random positions."""
    fireworks.clear()
    for _ in range(5): # 5 bursts
        cx = random.randint(100, WIDTH - 100)
        cy = random.randint(50, 250)
        for _ in range(40):
            fireworks.append(Particle(cx, cy))


# ------------ UTILS / GAME LOGIC ------------

def reset_board():
    """Reset board and state for a new game (before choosing mode)."""
    global board, current_player, winner
    board = [["" for _ in range(COLS)] for _ in range(ROWS)]
    current_player = "X"
    winner = None


def check_win():
    """Return 'X', 'O', or None depending on board state."""
    # rows
    for r in range(ROWS):
        if board[r][0] and board[r][0] == board[r][1] == board[r][2]:
            return board[r][0]
    # cols
    for c in range(COLS):
        if board[0][c] and board[0][c] == board[1][c] == board[2][c]:
            return board[0][c]
    # diagonals
    if board[0][0] and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
    return None


def board_full():
    """True if no empty cells."""
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] == "":
                return False
    return True


def ai_random_move():
    """Computer picks a random empty cell and places 'O'."""
    empties = [(r, c) for r in range(ROWS) for c in range(COLS) if board[r][c] == ""]
    if not empties:
        return
    r, c = random.choice(empties)
    board[r][c] = "O"


# ------------ DRAW FUNCTIONS ------------

def draw_text_center(text, font, color, y):
    surf = font.render(text, True, color)
    rect = surf.get_rect(center=(WIDTH//2, y))
    screen.blit(surf, rect)


def draw_menu():
    screen.fill(BG_COLOR)
    draw_text_center("Tic Tac Toe", font_big, TEXT_COLOR, 120)
    draw_text_center("Select Game Mode", font_mid, TEXT_COLOR, 190)

    mouse = pygame.mouse.get_pos()

    for rect, label in [(button_pvp, "Player vs Player"),
                        (button_pvc, "Player vs Computer")]:
        color = BTN_HOVER if rect.collidepoint(mouse) else BTN_COLOR
        pygame.draw.rect(screen, color, rect, border_radius=8)
        txt = font_mid.render(label, True, (255, 255, 255))
        txt_rect = txt.get_rect(center=rect.center)
        screen.blit(txt, txt_rect)


def draw_board():
    """Draw grid + X/O marks."""
    # background
    screen.fill(BG_COLOR)

    # grid lines
    for i in range(1, 3):
        pygame.draw.line(screen, GRID_COLOR, (i * CELL, 0), (i * CELL, BOARD_SIZE), 4)
        pygame.draw.line(screen, GRID_COLOR, (0, i * CELL), (BOARD_SIZE, i * CELL), 4)

    # marks
    padding = 40
    for r in range(ROWS):
        for c in range(COLS):
            mark = board[r][c]
            x = c * CELL
            y = r * CELL
            if mark == "X":
                pygame.draw.line(screen, X_COLOR,
                                 (x + padding, y + padding),
                                 (x + CELL - padding, y + CELL - padding), 6)
                pygame.draw.line(screen, X_COLOR,
                                 (x + padding, y + CELL - padding),
                                 (x + CELL - padding, y + padding), 6)
            elif mark == "O":
                pygame.draw.circle(screen, O_COLOR,
                                   (x + CELL // 2, y + CELL // 2),
                                   CELL // 2 - padding, 6)


def draw_game_hud(mode_name):
    """Draw info under the board: mode + current turn + reset hint."""
    pygame.draw.rect(screen, (25, 25, 50), (0, BOARD_SIZE, WIDTH, HEIGHT - BOARD_SIZE))

    mode_text = f"Mode: {mode_name}"
    turn_text = f"Turn: {current_player}"
    draw_text_center(mode_text, font_mid, TEXT_COLOR, BOARD_SIZE + 35)
    draw_text_center(turn_text, font_mid, TEXT_COLOR, BOARD_SIZE + 75)
    hint = "Click cells to play. ESC to quit."
    draw_text_center(hint, font_small, TEXT_COLOR, BOARD_SIZE + 115)


def draw_win_screen():
    screen.fill(BG_COLOR)
    if winner == "Draw":
        title = "It's a Draw!"
    elif winner == "X":
        title = "Player 1 (X) Wins!"
    else:
        title = "Player 2 / Computer (O) Wins!"

    draw_text_center(title, font_big, TEXT_COLOR, 150)
    draw_text_center("🎉 Congratulations! 🎉", font_mid, TEXT_COLOR, 210)

    mouse = pygame.mouse.get_pos()

    # Play Again button
    color = BTN_HOVER if button_play_again.collidepoint(mouse) else RESET_COLOR
    pygame.draw.rect(screen, color, button_play_again, border_radius=8)
    txt = font_mid.render("Play Again", True, (0, 0, 0))
    screen.blit(txt, txt.get_rect(center=button_play_again.center))

    # Quit button
    color = BTN_HOVER if button_quit.collidepoint(mouse) else BTN_COLOR
    pygame.draw.rect(screen, color, button_quit, border_radius=8)
    txt2 = font_mid.render("Quit", True, (255, 255, 255))
    screen.blit(txt2, txt2.get_rect(center=button_quit.center))

    # Fireworks
    for p in fireworks:
        p.draw(screen)


# ------------ CLICK HANDLERS ------------

def handle_click_menu(pos):
    global state
    if button_pvp.collidepoint(pos):
        reset_board()
        state = PLAYING_PVP
    elif button_pvc.collidepoint(pos):
        reset_board()
        state = PLAYING_PVC


def handle_click_game(pos, vs_computer):
    """Handle clicks on the board cells."""
    global current_player, state, winner

    if pos[1] >= BOARD_SIZE:
        return # clicked under board

    col = pos[0] // CELL
    row = pos[1] // CELL

    if board[row][col] != "":
        return # already taken

    # current player's move
    board[row][col] = current_player
    win = check_win()
    if win:
        winner = win
        state_to_win()
        return
    if board_full():
        winner = "Draw"
        state_to_win()
        return

    # switch turn
    if vs_computer:
        # human is X, AI is O
        if current_player == "X":
            current_player = "O"
            # AI move
            ai_random_move()
            win = check_win()
            if win:
                winner = win
                state_to_win()
                return
            if board_full():
                winner = "Draw"
                state_to_win()
                return
            current_player = "X"
    else:
        # PVP toggle X <-> O
        current_player = "O" if current_player == "X" else "X"


def handle_click_win(pos):
    global state, running
    if button_play_again.collidepoint(pos):
        reset_board()
        state = MENU
    elif button_quit.collidepoint(pos):
        pygame.event.post(pygame.event.Event(pygame.QUIT))


def state_to_win():
    """Switch to win screen and trigger fireworks."""
    global state
    state = WIN_SCREEN
    spawn_fireworks()

def play_music(file_music, volume):
    pygame.mixer.music.load(file_music)
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(-1)

# ------------ MAIN LOOP ------------

play_music(file_music, volume)
running = True
while running:
    clock.tick(FPS)

    # update fireworks while on win screen
    if state == WIN_SCREEN:
        for p in fireworks:
            p.update()
        fireworks = [p for p in fireworks if p.alive]

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if state == MENU:
                handle_click_menu(event.pos)
            elif state == PLAYING_PVP:
                handle_click_game(event.pos, vs_computer=False)
            elif state == PLAYING_PVC:
                handle_click_game(event.pos, vs_computer=True)
            elif state == WIN_SCREEN:
                handle_click_win(event.pos)

    # --- DRAW BY STATE ---
    if state == MENU:
        draw_menu()
    elif state == PLAYING_PVP:
        draw_board()
        draw_game_hud("Player vs Player")
    elif state == PLAYING_PVC:
        draw_board()
        draw_game_hud("Player vs Computer")
    elif state == WIN_SCREEN:
        draw_win_screen()

    pygame.display.flip()

pygame.quit()


