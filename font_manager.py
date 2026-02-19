import os
import sys
import urllib.request
import zipfile
import shutil
import hashlib

class FontManager:
    def __init__(self):
        self.font_cache_dir = os.path.join(os.path.expanduser("~"), ".snake_game_fonts")
        self.font_path = None
        self.fallback_fonts = []
        self._setup_fallback_fonts()

    def _setup_fallback_fonts(self):
        if sys.platform == "win32":
            self.fallback_fonts = ["msyh.ttc", "simsun.ttc", "arialuni.ttf", "simhei.ttf"]
        elif sys.platform == "darwin":
            self.fallback_fonts = ["STHeiti Light.ttc", "STHeiti Medium.ttc", "PingFang.ttc"]
        else:
            self.fallback_fonts = ["NotoSansCJK-Regular.ttc", "WenQuanYiMicroHei.ttf"]

    def get_font(self, size=24):
        if self.font_path and os.path.exists(self.font_path):
            return self.font_path
        return self._load_system_font(size)

    def _load_system_font(self, size):
        if sys.platform == "win32":
            font_paths = [
                "C:\\Windows\\Fonts\\msyh.ttc",
                "C:\\Windows\\Fonts\\simsun.ttc",
                "C:\\Windows\\Fonts\\arialuni.ttf",
                "C:\\Windows\\Fonts\\simhei.ttf",
            ]
        elif sys.platform == "darwin":
            font_paths = [
                "/System/Library/Fonts/STHeiti Light.ttc",
                "/System/Library/Fonts/STHeiti Medium.ttc",
                "/Library/Fonts/PingFang.ttc",
            ]
        else:
            font_paths = [
                "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
                "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            ]

        for font_path in font_paths:
            if os.path.exists(font_path):
                return font_path

        return self._download_and_load_font(size)

    def _download_and_load_font(self, size):
        os.makedirs(self.font_cache_dir, exist_ok=True)

        font_name = "NotoSansSC-Regular.ttf"
        font_url = f"https://github.com/googlefonts/noto-cjk/raw/main/Sans/OTF/SimplifiedChinese/{font_name}"
        local_font_path = os.path.join(self.font_cache_dir, font_name)

        if os.path.exists(local_font_path):
            self.font_path = local_font_path
            return local_font_path

        try:
            print(f"正在下载中文字体: {font_name}...")
            urllib.request.urlretrieve(font_url, local_font_path + ".tmp")

            if os.path.getsize(local_font_path + ".tmp") > 1000000:
                shutil.move(local_font_path + ".tmp", local_font_path)
                self.font_path = local_font_path
                print(f"字体下载成功: {local_font_path}")
                return local_font_path
            else:
                if os.path.exists(local_font_path + ".tmp"):
                    os.remove(local_font_path + ".tmp")
        except Exception as e:
            print(f"字体下载失败: {e}")
            if os.path.exists(local_font_path + ".tmp"):
                os.remove(local_font_path + ".tmp")

        return self._use_pygame_default_font(size)

    def _use_pygame_default_font(self, size):
        try:
            import pygame
            font = pygame.font.Font(None, size)
            return font
        except:
            return None

    def cleanup(self):
        if os.path.exists(self.font_cache_dir):
            try:
                shutil.rmtree(self.font_cache_dir)
            except:
                pass
