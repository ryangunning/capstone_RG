import pygame
import random
import sys

# --- Initialization ---
pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Hub - Casino Edition")
clock = pygame.time.Clock()
FPS = 60

# --- Level Unlocks ---
level2 = False
level3 = False
level4 = False
level5 = False
level6 = False


# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GREEN = (34, 139, 34)
DARK_GREEN = (0, 80, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
BLUE = (70, 130, 180)
GOLD = (218, 165, 32)

# --- Fonts ---
TITLE_FONT = pygame.font.SysFont("Arial", 48, bold=True)
FONT = pygame.font.SysFont("Arial", 28, bold=True)
SMALL_FONT = pygame.font.SysFont("Arial", 20)


# --- Helper Functions ---
def create_deck():
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    deck = []
    for suit in suits:
        for rank in ranks:
            value = int(rank) if rank.isdigit() else (11 if rank == 'A' else 10)
            deck.append({'rank': rank, 'suit': suit, 'value': value})
    random.shuffle(deck)
    return deck


def calculate_hand(hand):
    value = sum(card['value'] for card in hand)
    aces = sum(1 for card in hand if card['rank'] == 'A')
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value


def draw_text(text, font, color, surface, x, y, center=False):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect()
    if center:
        textrect.center = (x, y)
    else:
        textrect.topleft = (x, y)
    surface.blit(textobj, textrect)


def draw_button(surface, color, rect, text, font, text_color):
    pygame.draw.rect(surface, color, rect, border_radius=10)
    pygame.draw.rect(surface, BLACK, rect, 3, border_radius=10)
    draw_text(text, font, text_color, surface, rect.centerx, rect.centery, center=True)


class App:
    def __init__(self):
        self.state = "MENU"
        self.balance = 1000
        self.current_bet = 0

        # Menu Setup
        self.games = ["Blackjack", "Video Poker", "Roulette", "Baccarat", "Slots", "Texas Holdem"]
        self.grid_rects = []
        self.setup_menu_grid()

        # Blackjack variables
        self.deck = []
        self.player_hand = []
        self.dealer_hand = []
        self.bj_state = "BETTING"  # BETTING, PLAYING, GAME_OVER
        self.message = ""

    def setup_menu_grid(self):
        cols, rows = 3, 2
        margin = 30
        btn_width = (WIDTH - (cols + 1) * margin) // cols
        btn_height = 150
        start_y = 200
        for row in range(rows):
            for col in range(cols):
                x = margin + col * (btn_width + margin)
                y = start_y + row * (btn_height + margin)
                self.grid_rects.append(pygame.Rect(x, y, btn_width, btn_height))

    def start_blackjack(self):
        self.state = "BLACKJACK"
        self.bj_state = "BETTING"
        self.current_bet = 0
        self.message = ""

    def deal_cards(self):
        if self.current_bet <= 0:
            self.message = "Place a bet first!"
            return
        self.deck = create_deck()
        self.player_hand = [self.deck.pop(), self.deck.pop()]
        self.dealer_hand = [self.deck.pop(), self.deck.pop()]

        # Check for natural Blackjack
        if calculate_hand(self.player_hand) == 21:
            self.resolve_game("Blackjack! 3:2 Payout", multiplier=2.5)
        else:
            self.bj_state = "PLAYING"

    def resolve_game(self, msg, multiplier=2):
        self.message = msg
        self.balance += int(self.current_bet * multiplier)
        self.bj_state = "GAME_OVER"

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if self.state == "MENU":
                    self.handle_menu_events(event)
                elif self.state == "BLACKJACK":
                    self.handle_blackjack_events(event)

            screen.fill(GRAY)
            if self.state == "MENU":
                self.draw_menu()
            elif self.state == "BLACKJACK":
                self.draw_blackjack()
            pygame.display.flip()
            clock.tick(FPS)

    def handle_menu_events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, rect in enumerate(self.grid_rects):
                if rect.collidepoint(event.pos):
                    if i == 0: self.start_blackjack()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 2 and level2 == True:
            # have video poker code open here
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3 and level3 == True:
            # have roulette code open here
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 4 and level4 == True:
            # have baccarat code open here
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 5 and level5 == True:
            # have slots code open here
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 6 and level6 == True:
            # have texas holdem code open here
    def handle_blackjack_events(self, event):
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return

        m_pos = event.pos
        # Global Back Button
        if pygame.Rect(20, 20, 100, 40).collidepoint(m_pos):
            self.state = "MENU"

        if self.bj_state == "BETTING":
            # Bet buttons
            if pygame.Rect(200, 400, 80, 50).collidepoint(m_pos) and self.balance >= 5:
                self.current_bet += 5
                self.balance -= 5
            elif pygame.Rect(300, 400, 80, 50).collidepoint(m_pos) and self.balance >= 25:
                self.current_bet += 25
                self.balance -= 25
            elif pygame.Rect(400, 400, 80, 50).collidepoint(m_pos) and self.balance >= 100:
                self.current_bet += 100
                self.balance -= 100
            elif (pygame.Rect(200, 400, 80, 50).collidepoint(m_pos) or pygame.Rect(300, 400, 80, 50).collidepoint(m_pos) or pygame.Rect(400, 400, 80, 50).collidepoint(m_pos)) and self.balance < 5:
                self.message = "You don't have enough money!"
            if pygame.Rect(500, 400, 100, 50).collidepoint(m_pos):
                self.current_bet += self.balance
                self.balance = 0
            if pygame.Rect(350, 480, 200, 60).collidepoint(m_pos) and self.current_bet > 0:
                self.deal_cards()

        elif self.bj_state == "PLAYING":
            if pygame.Rect(WIDTH // 2 - 150, HEIGHT - 100, 120, 50).collidepoint(m_pos):  # HIT
                self.player_hand.append(self.deck.pop())
                if calculate_hand(self.player_hand) > 21:
                    self.message = "Bust! Dealer wins."
                    self.bj_state = "GAME_OVER"

            elif pygame.Rect(WIDTH // 2 + 30, HEIGHT - 100, 120, 50).collidepoint(m_pos):  # STAND
                while calculate_hand(self.dealer_hand) < 17:
                    self.dealer_hand.append(self.deck.pop())

                p_val, d_val = calculate_hand(self.player_hand), calculate_hand(self.dealer_hand)
                if d_val > 21 or p_val > d_val:
                    self.resolve_game("You Win!", 2)
                elif p_val < d_val:
                    self.message = "Dealer Wins!"; self.bj_state = "GAME_OVER"
                else:
                    self.resolve_game("Push (Tie)", 1)

        elif self.bj_state == "GAME_OVER":
            if pygame.Rect(WIDTH // 2 - 100, HEIGHT - 80, 200, 50).collidepoint(m_pos):
                if self.balance <= 0 and self.current_bet == 0: self.balance = 100  # Mercy reset
                self.start_blackjack()

    def draw_menu(self):
        draw_text("GAME HUB", TITLE_FONT, BLACK, screen, WIDTH // 2, 80, center=True)
        draw_text(f"Wallet: ${self.balance}", FONT, DARK_GREEN, screen, WIDTH // 2, 140, center=True)
        for i, rect in enumerate(self.grid_rects):
            color = GREEN if i == 0 else DARK_GRAY
            draw_button(screen, color, rect, self.games[i], FONT, WHITE)

    def draw_blackjack(self):
        screen.fill(DARK_GREEN)
        draw_button(screen, GRAY, pygame.Rect(20, 20, 100, 40), "<- Menu", SMALL_FONT, BLACK)
        draw_text(f"Balance: ${self.balance}", FONT, GOLD, screen, WIDTH - 180, 30)
        draw_text(f"Bet: ${self.current_bet}", FONT, WHITE, screen, WIDTH - 180, 70)

        if self.bj_state == "BETTING":
            draw_text("Place Your Bet", TITLE_FONT, WHITE, screen, WIDTH // 2, 250, center=True)
            draw_text(self.message, SMALL_FONT, RED, screen, WIDTH // 2, 320, center=True)
            draw_button(screen, WHITE, pygame.Rect(200, 400, 80, 50), "+$5", SMALL_FONT, BLACK)
            draw_button(screen, WHITE, pygame.Rect(300, 400, 80, 50), "+$25", SMALL_FONT, BLACK)
            draw_button(screen, WHITE, pygame.Rect(400, 400, 80, 50), "+$100", SMALL_FONT, BLACK)
            draw_button(screen, RED, pygame.Rect(500, 400, 100, 50), "ALL IN", SMALL_FONT, WHITE)
            draw_button(screen, GOLD, pygame.Rect(350, 480, 200, 60), "DEAL", FONT, BLACK)

        else:
            # Drawing hands (same logic as before)
            for i, card in enumerate(self.dealer_hand):
                x = WIDTH // 2 - (len(self.dealer_hand) * 40) + i * 80
                if i == 1 and self.bj_state == "PLAYING":
                    pygame.draw.rect(screen, BLUE, (x, 100, 60, 90), border_radius=5)
                else:
                    self.draw_card(card, x, 100)

            for i, card in enumerate(self.player_hand):
                x = WIDTH // 2 - (len(self.player_hand) * 40) + i * 80
                self.draw_card(card, x, 300)

            if self.bj_state == "PLAYING":
                draw_button(screen, GRAY, pygame.Rect(WIDTH // 2 - 150, HEIGHT - 100, 120, 50), "HIT", FONT, BLACK)
                draw_button(screen, GRAY, pygame.Rect(WIDTH // 2 + 30, HEIGHT - 100, 120, 50), "STAND", FONT, BLACK)
            else:
                draw_text(self.message, FONT, WHITE, screen, WIDTH // 2, HEIGHT - 140, center=True)
                draw_button(screen, WHITE, pygame.Rect(WIDTH // 2 - 100, HEIGHT - 80, 200, 50), "New Round", FONT,
                            BLACK)

    def draw_card(self, card, x, y):
        rect = pygame.Rect(x, y, 60, 90)
        pygame.draw.rect(screen, WHITE, rect, border_radius=5)
        color = RED if card['suit'] in ['Hearts', 'Diamonds'] else BLACK
        draw_text(card['rank'], SMALL_FONT, color, screen, x + 5, y + 5)
        draw_text(card['suit'][0], SMALL_FONT, color, screen, x + 5, y + 25)


if __name__ == "__main__":
    App().run()