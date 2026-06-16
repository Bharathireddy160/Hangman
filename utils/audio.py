import pygame
import os

class Audio:
    _instance = None
    _initialized = False

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Audio, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if Audio._initialized:
            return

        pygame.mixer.init()

        self.path = "assets/sounds/"

        # 🎵 MUSIC
        self.menu_music = self._music("menu.wav")

        # 🔊 SFX
        self.s_click = self._sound("click.wav")
        self.s_win = self._sound("win.wav")
        self.s_lose = self._sound("lose.mp3")

        Audio._initialized = True

    # ---------- HELPERS ----------
    def _sound(self, file):
        try:
            return pygame.mixer.Sound(os.path.join(self.path, file))
        except:
            print(f"[AUDIO] Missing sound: {file}")
            return None

    def _music(self, file):
        return os.path.join(self.path, file)

    # ---------- MUSIC ----------
    def play_menu_music(self):
        try:
            pygame.mixer.music.load(self.menu_music)
            pygame.mixer.music.set_volume(0.5)
            pygame.mixer.music.play(-1)
        except:
            print("[AUDIO] menu music missing")

    def stop_music(self):
        pygame.mixer.music.stop()

    # ---------- SFX API (CLEAN CALLS) ----------
    def click(self):
        if self.s_click:
            self.s_click.play()

    def win(self):
        if self.s_win:
            self.s_win.play()

    def lose(self):
        if self.s_lose:
            self.s_lose.play()