import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from datetime import datetime, timedelta
import ctypes
from ctypes import wintypes
import pystray
from PIL import Image, ImageDraw
import sys
import webbrowser
import platform
import locale
import json
import os
import logging

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Windows API 상수
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002
ES_AWAYMODE_REQUIRED = 0x00000040

# 버전 정보
VERSION = "1.0.0"
AUTHOR_NAME = "Isaac Kwon"
AUTHOR_WEBSITE = "https://www.codeslog.com"
BUY_ME_COFFEE_URL = "https://buymeacoffee.com/isaaceryn"

# UI 상수
ICON_SIZE = 64
ICON_ELLIPSE_START = 16
ICON_ELLIPSE_END = 48
ICON_COLOR_ACTIVE = 'green'
ICON_COLOR_INACTIVE = 'gray'
ICON_BACKGROUND_COLOR = 'white'
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 380
PADDING_MAIN = "20"
PADDING_SETTINGS = "15"
PADDING_ABOUT = "30"
PADDING_LANG_FRAME = "20"
PADY_TITLE = (0, 20)
PADY_STATUS = 10
PADY_TIME = 5
PADY_SETTINGS = 10
PADY_BUTTON = 20
PADY_ABOUT = (20, 0)
PADX_RADIO = 15
PADY_RADIO = 12
PADX_SPINBOX = 10
PADX_BUTTON = 5
TIME_UPDATE_INTERVAL_MS = 1000

# Spinbox 상수
SPINBOX_HOURS_MIN = 0
SPINBOX_HOURS_MAX = 23
SPINBOX_MINUTES_MIN = 0
SPINBOX_MINUTES_MAX = 59
SPINBOX_WIDTH = 8
SPINBOX_DEFAULT_HOURS = 1
SPINBOX_DEFAULT_MINUTES = 0

# 폰트 상수
FONT_SIZE_NORMAL = 10
FONT_SIZE_LARGE = 12
FONT_SIZE_TITLE = 16
FONT_SIZE_ABOUT_TITLE = 18
FONT_SIZE_PYTHON_VERSION = 9
FONT_DEFAULT = "TkDefaultFont"

# 버튼 상수
BUTTON_WIDTH_SETTINGS = 18
BUTTON_WIDTH_ABOUT = 15

# 문자열 상수
MODE_DEFAULT = "timed"
MODE_TIMED_VALUE = "timed"
LANGUAGE_KO = "ko"
LANGUAGE_EN = "en"
LANGUAGE_DEFAULT = LANGUAGE_EN
MENU_SEPARATOR_TEXT = "---"
ERROR_DIALOG_TITLE = "Error"
CONFIG_FILENAME = "config.json"
CONFIG_KEY_LANGUAGE = "language"
JSON_INDENT = 2
ENCODING_UTF8 = "utf-8"

# Windows 레지스트리 상수
REGISTRY_KEY_INTERNATIONAL = r"Control Panel\International"
REGISTRY_VALUE_LOCALE_NAME = "LocaleName"

# 설정 파일 경로 함수
def get_config_file_path():
    """설정 파일 경로 반환 (PyInstaller 빌드 시에도 작동)"""
    if getattr(sys, 'frozen', False):
        # PyInstaller로 빌드된 경우
        base_path = os.path.dirname(sys.executable)
    else:
        # 개발 환경
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, CONFIG_FILENAME)

# 다국어 텍스트 딕셔너리
# LANGUAGES는 src/_languages.py에서 자동 생성됩니다 (scripts/sync_locales.py 실행 시)
# LANGUAGES is auto-generated in src/_languages.py (when running scripts/sync_locales.py)
try:
    from ._languages import LANGUAGES
except ImportError:
    # Fallback: 직접 import 시도 (개발 환경)
    # Fallback: try direct import (development environment)
    try:
        from _languages import LANGUAGES
    except ImportError:
        # 최후의 수단: 빌드 전에 sync_locales.py를 실행해야 함
        # Last resort: sync_locales.py must be run before building
        logger.error("LANGUAGES not found. Please run: py scripts/sync_locales.py")
        logger.error("LANGUAGES를 찾을 수 없습니다. 실행하세요: py scripts/sync_locales.py")
        raise

def detect_system_language():
    """OS 언어 감지"""
    try:
        # Windows에서 시스템 언어 감지
        if platform.system() == "Windows":
            import winreg
            try:
                key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, REGISTRY_KEY_INTERNATIONAL)
                locale_name = winreg.QueryValueEx(key, REGISTRY_VALUE_LOCALE_NAME)[0]
                winreg.CloseKey(key)
                if locale_name.startswith(LANGUAGE_KO):
                    return LANGUAGE_KO
            except (OSError, FileNotFoundError, PermissionError) as e:
                logger.warning(f"Failed to read Windows registry: {e}")
        else:
            # Linux/Mac에서 언어 감지
            try:
                lang = locale.getdefaultlocale()[0]
                if lang and lang.startswith(LANGUAGE_KO):
                    return LANGUAGE_KO
            except (locale.Error, AttributeError) as e:
                logger.warning(f"Failed to detect locale: {e}")
    except Exception as e:
        logger.error(f"Unexpected error in language detection: {e}")
    return LANGUAGE_DEFAULT

def load_config():
    """설정 파일 로드"""
    config_file = get_config_file_path()
    config = {}
    
    logger.debug(f"Loading config from: {config_file}")
    logger.debug(f"Config file exists: {os.path.exists(config_file)}")
    
    try:
        if os.path.exists(config_file):
            with open(config_file, "r", encoding=ENCODING_UTF8) as f:
                loaded_config = json.load(f)
                logger.debug(f"Loaded config content: {loaded_config}")
                # 로드된 설정이 딕셔너리인지 확인
                if isinstance(loaded_config, dict):
                    config = loaded_config
                    logger.info(f"Config loaded successfully: {config}")
                else:
                    logger.warning(f"Config is not a dict: {type(loaded_config)}")
        else:
            logger.debug(f"Config file does not exist at: {config_file}")
    except (FileNotFoundError, json.JSONDecodeError, PermissionError, OSError) as e:
        # 에러 발생 시 빈 딕셔너리 사용
        logger.error(f"Config load error: {e}", exc_info=True)
        config = {}
    except Exception as e:
        logger.error(f"Unexpected error loading config: {e}", exc_info=True)
        config = {}
    
    # 언어가 설정되지 않았거나 유효하지 않으면 OS 언어 감지
    language = config.get(CONFIG_KEY_LANGUAGE)
    logger.debug(f"Language from config: {language}")
    logger.debug(f"Language is valid: {language in LANGUAGES if language else False}")
    
    if not language or language not in LANGUAGES:
        detected_lang = detect_system_language()
        logger.info(f"Using detected language: {detected_lang}")
        config[CONFIG_KEY_LANGUAGE] = detected_lang
    else:
        logger.info(f"Using saved language: {language}")
    
    return config

def save_config(config):
    """설정 파일 저장"""
    config_file = get_config_file_path()
    logger.debug(f"Saving config to: {config_file}")
    logger.debug(f"Config to save: {config}")
    
    try:
        # 디렉토리가 없으면 생성
        config_dir = os.path.dirname(config_file)
        if not os.path.exists(config_dir):
            os.makedirs(config_dir)
            logger.debug(f"Created config directory: {config_dir}")
        
        with open(config_file, "w", encoding=ENCODING_UTF8) as f:
            json.dump(config, f, ensure_ascii=False, indent=JSON_INDENT)
        
        # 저장 확인
        if os.path.exists(config_file):
            with open(config_file, "r", encoding=ENCODING_UTF8) as f:
                saved_content = json.load(f)
            logger.info(f"Config saved successfully. Verified content: {saved_content}")
            return True
        else:
            logger.error("Config file was not created!")
            return False
    except (PermissionError, OSError, json.JSONEncodeError) as e:
        logger.error(f"Config save error: {e}", exc_info=True)
        return False
    except Exception as e:
        logger.error(f"Unexpected error saving config: {e}", exc_info=True)
        return False

# 한글 폰트 설정 (Windows 시스템 폰트)
def get_korean_font():
    """Windows 시스템의 한글 폰트 반환"""
    # Windows에서 사용 가능한 한글 폰트 목록
    # Tkinter는 폰트가 없어도 자동으로 대체 폰트를 사용하므로
    # 단순히 우선순위에 따라 첫 번째 폰트를 반환
    fonts = ["맑은 고딕", "Malgun Gothic", "NanumGothic", "나눔고딕", "Gulim", "굴림"]
    
    # Windows 시스템에서 일반적으로 사용 가능한 폰트 반환
    # 맑은 고딕은 Windows 7 이상에 기본 설치되어 있음
    return fonts[0] if fonts else FONT_DEFAULT

class StayAwake:
    def __init__(self):
        self.is_active = False
        self.end_time = None
        self.timer_thread = None
        self.tray_icon = None
        self.root = None
        self.korean_font = get_korean_font()
        self.font_size_normal = FONT_SIZE_NORMAL
        self.font_size_large = FONT_SIZE_LARGE
        self.font_size_title = FONT_SIZE_TITLE
        
        # 설정 로드 (프로그램 시작 시 먼저 로드)
        self.config = load_config()
        
        # 언어 설정 확인 및 적용
        saved_language = self.config.get(CONFIG_KEY_LANGUAGE)
        
        logger.debug(f"Loaded config: {self.config}")
        logger.debug(f"Saved language: {saved_language}")
        logger.debug(f"Available languages: {list(LANGUAGES.keys())}")
        
        if saved_language and saved_language in LANGUAGES:
            # 저장된 언어가 유효하면 사용
            self.language = saved_language
            logger.info(f"Using saved language: {self.language}")
        else:
            # 저장된 언어가 없거나 유효하지 않으면 OS 언어 감지
            detected_lang = detect_system_language()
            self.language = detected_lang
            self.config[CONFIG_KEY_LANGUAGE] = self.language
            # 설정 저장
            save_config(self.config)
            logger.info(f"Using detected language (saved language invalid): {self.language}")
        
        self.texts = LANGUAGES.get(self.language, LANGUAGES[LANGUAGE_DEFAULT])
        logger.debug(f"Final language: {self.language}, texts loaded: {bool(self.texts)}")
        
    def prevent_sleep(self):
        """절전 모드 방지 활성화"""
        ctypes.windll.kernel32.SetThreadExecutionState(
            ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
        )
        
    def allow_sleep(self):
        """절전 모드 방지 비활성화"""
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        
    def start(self, duration_minutes=None):
        """절전 모드 방지 시작"""
        if self.is_active:
            return
            
        self.is_active = True
        if duration_minutes:
            self.end_time = datetime.now() + timedelta(minutes=duration_minutes)
            self.timer_thread = threading.Thread(target=self._timer_worker, daemon=True)
            self.timer_thread.start()
        else:
            self.end_time = None
            
        self.prevent_sleep()
        
    def stop(self):
        """절전 모드 방지 중지"""
        if not self.is_active:
            return
            
        self.is_active = False
        self.end_time = None
        self.allow_sleep()
        
    def _timer_worker(self):
        """타이머 워커 스레드"""
        while self.is_active and self.end_time:
            if datetime.now() >= self.end_time:
                self.stop()
                if self.root:
                    self.root.after(0, self._on_timer_expired)
                if self.tray_icon:
                    self.tray_icon.notify(self.texts["timer_expired"], "StayAwake")
                break
            time.sleep(1)
            
    def _on_timer_expired(self):
        """타이머 만료 시 GUI 업데이트"""
        if hasattr(self, 'status_label'):
            self.status_label.config(
                text=self.texts["status_inactive"], 
                foreground="gray",
                font=(self.korean_font, self.font_size_large)
            )
        if hasattr(self, 'time_label'):
            self.time_label.config(
                text=f"{self.texts['remaining_time']} -",
                font=(self.korean_font, self.font_size_normal)
            )
        if hasattr(self, 'start_button'):
            self.start_button.config(state="normal")
        if hasattr(self, 'stop_button'):
            self.stop_button.config(state="disabled")
        if hasattr(self, 'mode_combo'):
            self.mode_combo.configure(state="readonly")
        # 모드에 따라 시간 설정 활성화/비활성화
        self._on_mode_changed()
            
    def get_remaining_time(self):
        """남은 시간 반환 (초)"""
        if not self.is_active or not self.end_time:
            return None
        remaining = (self.end_time - datetime.now()).total_seconds()
        return max(0, int(remaining))
        
    def create_tray_icon(self):
        """시스템 트레이 아이콘 생성"""
        # 간단한 아이콘 이미지 생성
        image = Image.new('RGB', (ICON_SIZE, ICON_SIZE), color=ICON_BACKGROUND_COLOR)
        draw = ImageDraw.Draw(image)
        icon_color = ICON_COLOR_ACTIVE if self.is_active else ICON_COLOR_INACTIVE
        draw.ellipse([ICON_ELLIPSE_START, ICON_ELLIPSE_START, ICON_ELLIPSE_END, ICON_ELLIPSE_END], fill=icon_color)
        
        menu_items = [
            pystray.MenuItem(self.texts["tray_open"], self._show_window, default=True),
            pystray.MenuItem(self.texts["tray_start"], self._tray_start, enabled=not self.is_active),
            pystray.MenuItem(self.texts["tray_stop"], self._tray_stop, enabled=self.is_active),
        ]
        # Separator 추가 (pystray 버전에 따라 다를 수 있음)
        try:
            menu_items.append(pystray.Menu.SEPARATOR)
        except AttributeError:
            # SEPARATOR가 없으면 빈 메뉴 아이템으로 대체
            menu_items.append(pystray.MenuItem(lambda text: MENU_SEPARATOR_TEXT, lambda: None))
        menu_items.append(pystray.MenuItem(self.texts["tray_exit"], self._quit_application))
        
        menu = pystray.Menu(*menu_items)
        
        self.tray_icon = pystray.Icon("StayAwake", image, "StayAwake", menu)
        
    def _show_window(self, icon=None, item=None):
        """창 표시"""
        if self.root:
            self.root.deiconify()
            self.root.lift()
            self.root.focus_force()
            
    def _tray_start(self, icon=None, item=None):
        """트레이에서 시작"""
        if self.root:
            self.root.after(0, lambda: self._start_prevention())
            
    def _tray_stop(self, icon=None, item=None):
        """트레이에서 중지"""
        if self.root:
            self.root.after(0, self._stop_prevention)
            
    def _start_unlimited(self):
        """무제한 시작"""
        self.start()
        self._update_ui()
        self._update_tray_menu()
        self._update_tray_icon()
        
    def _stop_prevention(self):
        """중지"""
        self.stop()
        self._update_ui()
        self._update_tray_menu()
        self._update_tray_icon()
        
    def _update_tray_icon(self):
        """트레이 아이콘 업데이트"""
        if self.tray_icon:
            image = Image.new('RGB', (ICON_SIZE, ICON_SIZE), color=ICON_BACKGROUND_COLOR)
            draw = ImageDraw.Draw(image)
            icon_color = ICON_COLOR_ACTIVE if self.is_active else ICON_COLOR_INACTIVE
            draw.ellipse([ICON_ELLIPSE_START, ICON_ELLIPSE_START, ICON_ELLIPSE_END, ICON_ELLIPSE_END], fill=icon_color)
            self.tray_icon.icon = image
        
    def _update_tray_menu(self):
        """트레이 메뉴 업데이트"""
        if self.tray_icon:
            menu_items = [
                pystray.MenuItem(self.texts["tray_open"], self._show_window, default=True),
                pystray.MenuItem(self.texts["tray_start"], self._tray_start, enabled=not self.is_active),
                pystray.MenuItem(self.texts["tray_stop"], self._tray_stop, enabled=self.is_active),
            ]
            # Separator 추가
            try:
                menu_items.append(pystray.Menu.SEPARATOR)
            except AttributeError:
                menu_items.append(pystray.MenuItem(lambda text: MENU_SEPARATOR_TEXT, lambda: None))
            menu_items.append(pystray.MenuItem(self.texts["tray_exit"], self._quit_application))
            
            menu = pystray.Menu(*menu_items)
            self.tray_icon.menu = menu
            
    def _quit_application(self, icon=None, item=None):
        """애플리케이션 종료"""
        self.stop()
        if self.tray_icon:
            self.tray_icon.stop()
        if self.root:
            self.root.quit()
            self.root.destroy()
        sys.exit(0)
        
    def _validate_number(self, value):
        """숫자 입력 검증"""
        if value == "":
            return True
        try:
            int(value)
            return True
        except ValueError:
            return False
    
    def _on_mode_changed(self, event=None):
        """모드 변경 시 호출"""
        selected = self.mode_var.get()
        if selected == self.texts["mode_timed"]:
            # 설정한 시간 동안 모드: 시간 설정 활성화
            self._enable_time_setting()
        else:
            # 무제한 모드: 시간 설정 비활성화
            self._disable_time_setting()
    
    def _enable_time_setting(self):
        """시간 설정 활성화"""
        if hasattr(self, 'minutes_spinbox'):
            self.minutes_spinbox.configure(state="normal")
        if hasattr(self, 'hours_spinbox'):
            self.hours_spinbox.configure(state="normal")
    
    def _disable_time_setting(self):
        """시간 설정 비활성화"""
        if hasattr(self, 'minutes_spinbox'):
            self.minutes_spinbox.configure(state="disabled")
        if hasattr(self, 'hours_spinbox'):
            self.hours_spinbox.configure(state="disabled")
    
    def _update_ui(self):
        """UI 업데이트"""
        if not hasattr(self, 'status_label'):
            return
            
        if self.is_active:
            self.status_label.config(
                text=self.texts["status_active"], 
                foreground="green",
                font=(self.korean_font, self.font_size_large)
            )
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            # 모드 선택 비활성화
            if hasattr(self, 'mode_combo'):
                self.mode_combo.configure(state="disabled")
            # 메뉴 업데이트
            if hasattr(self, 'menu_stop_index'):
                try:
                    menubar = self.root.nametowidget(".!menu")
                    file_menu = menubar.nametowidget(menubar.entrycget(0, "menu"))
                    file_menu.entryconfig(self.menu_stop_index, state="normal")
                except (tk.TclError, AttributeError, KeyError) as e:
                    logger.debug(f"Failed to update menu: {e}")
                    pass
        else:
            self.status_label.config(
                text=self.texts["status_inactive"], 
                foreground="gray",
                font=(self.korean_font, self.font_size_large)
            )
            self.start_button.config(state="normal")
            self.stop_button.config(state="disabled")
            # 모드 선택 활성화
            if hasattr(self, 'mode_combo'):
                self.mode_combo.configure(state="readonly")
            # 모드에 따라 시간 설정 활성화/비활성화
            self._on_mode_changed()
            # 메뉴 업데이트
            if hasattr(self, 'menu_stop_index'):
                try:
                    menubar = self.root.nametowidget(".!menu")
                    file_menu = menubar.nametowidget(menubar.entrycget(0, "menu"))
                    file_menu.entryconfig(self.menu_stop_index, state="disabled")
                except (tk.TclError, AttributeError, KeyError) as e:
                    logger.debug(f"Failed to update menu: {e}")
                    pass
            
    def _update_time_display(self):
        """시간 표시 업데이트"""
        if not hasattr(self, 'time_label'):
            return
            
        if self.is_active and self.end_time:
            remaining = self.get_remaining_time()
            if remaining:
                hours = remaining // 3600
                minutes = (remaining % 3600) // 60
                seconds = remaining % 60
                self.time_label.config(
                    text=f"{self.texts['remaining_time']} {hours:02d}:{minutes:02d}:{seconds:02d}",
                    font=(self.korean_font, self.font_size_normal)
                )
            else:
                self.time_label.config(
                    text=self.texts["remaining_time_expired"],
                    font=(self.korean_font, self.font_size_normal)
                )
        elif self.is_active:
            self.time_label.config(
                text=self.texts["remaining_time_unlimited"],
                font=(self.korean_font, self.font_size_normal)
            )
        else:
            self.time_label.config(
                text=f"{self.texts['remaining_time']} -",
                font=(self.korean_font, self.font_size_normal)
            )
            
    def create_gui(self):
        """GUI 생성"""
        self.root = tk.Tk()
        self.root.title(self.texts["app_title"])
        self.root.resizable(False, False)
        
        # 접근성: 창 제목 설정
        self.root.wm_attributes("-topmost", False)
        
        # 창 닫기 시 최소화로 처리
        self.root.protocol("WM_DELETE_WINDOW", self._hide_window)
        
        # 창을 화면 중앙에 배치 (먼저 숨김 처리)
        self.root.withdraw()
        self.root.update_idletasks()
        
        width = WINDOW_WIDTH
        height = WINDOW_HEIGHT
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        
        # 창 표시
        self.root.deiconify()
        
        # 메뉴바 생성
        self._create_menu_bar()
        
        # 키보드 단축키 설정
        self._setup_keyboard_shortcuts()
        
        # 접근성 참고사항:
        # - 키보드 단축키: Ctrl+S (시작), Ctrl+X (중지), Ctrl+Q (종료), Ctrl+L (설정), F1 (정보), Enter (시작), Escape (숨기기)
        # - 탭 순서: 위젯 생성 순서대로 자동 설정됨
        # - 위젯에 name 속성을 설정하여 스크린 리더 지원 향상
        
        # 메인 프레임
        main_frame = ttk.Frame(self.root, padding=PADDING_MAIN)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 제목
        title_label = ttk.Label(
            main_frame, 
            text=self.texts["title"], 
            font=(self.korean_font, self.font_size_title, "bold")
        )
        title_label.pack(pady=PADY_TITLE)
        
        # 상태 표시
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=PADY_STATUS)
        
        self.status_label = ttk.Label(
            status_frame, 
            text=self.texts["status_inactive"], 
            font=(self.korean_font, self.font_size_large)
        )
        self.status_label.pack()
        
        # 시간 표시
        self.time_label = ttk.Label(
            status_frame, 
            text=f"{self.texts['remaining_time']} -", 
            font=(self.korean_font, self.font_size_normal)
        )
        self.time_label.pack(pady=PADY_TIME)
        
        # 모드 및 시간 설정을 하나의 프레임으로 묶기
        settings_frame = ttk.LabelFrame(
            main_frame, 
            text=self.texts["operation_mode"],  # 동작 모드 제목
            padding=PADDING_SETTINGS
        )
        settings_frame.pack(fill=tk.X, pady=PADY_SETTINGS)
        
        # 동작방식 선택 (레이블과 콤보박스를 같은 줄에)
        mode_select_frame = ttk.Frame(settings_frame)
        mode_select_frame.pack(fill=tk.X, pady=5)
        
        # 레이블 너비를 충분히 크게 설정 (영문 텍스트 고려)
        label_width = max(len(self.texts["operation_method"]) + 1, len(self.texts["time_setting_label"]) + 1, 18)
        
        mode_label = ttk.Label(
            mode_select_frame,
            text=self.texts["operation_method"] + ":",
            font=(self.korean_font, self.font_size_normal),
            width=label_width  # 영문 텍스트도 잘리지 않도록 충분한 너비
        )
        mode_label.pack(side=tk.LEFT, padx=5)
        
        self.mode_var = tk.StringVar(value=MODE_DEFAULT)
        mode_combo = ttk.Combobox(
            mode_select_frame,
            textvariable=self.mode_var,
            values=[self.texts["mode_timed"], self.texts["mode_unlimited"]],
            state="readonly",
            width=20,
            font=(self.korean_font, self.font_size_normal)
        )
        mode_combo.pack(side=tk.LEFT, padx=PADX_BUTTON)
        mode_combo.current(0)  # 기본값: 설정한 시간 동안
        mode_combo.bind("<<ComboboxSelected>>", self._on_mode_changed)
        self.mode_combo = mode_combo
        
        # 시간설정 프레임
        self.time_frame = ttk.Frame(settings_frame)
        self.time_frame.pack(fill=tk.X, pady=5)
        
        # 시간설정 레이블
        time_setting_label = ttk.Label(
            self.time_frame,
            text=self.texts["time_setting_label"] + ":",
            font=(self.korean_font, self.font_size_normal),
            width=label_width  # 동작방식 레이블과 같은 너비로 정렬
        )
        time_setting_label.pack(side=tk.LEFT, padx=5)
        
        # 시간 입력 프레임 (콤보박스와 같은 시작 위치)
        time_input_frame = ttk.Frame(self.time_frame)
        time_input_frame.pack(side=tk.LEFT, padx=PADX_BUTTON)
        
        # 시간 입력
        hours_input_frame = ttk.Frame(time_input_frame)
        hours_input_frame.pack(side=tk.LEFT)
        
        self.hours_spinbox = tk.Spinbox(
            hours_input_frame,
            from_=SPINBOX_HOURS_MIN,
            to=SPINBOX_HOURS_MAX,
            width=SPINBOX_WIDTH,
            font=(self.korean_font, self.font_size_normal),
            validate="key",
            validatecommand=(self.root.register(self._validate_number), "%P"),
            name="hours_spinbox"  # 접근성: 이름 지정
        )
        self.hours_spinbox.pack(side=tk.LEFT)
        self.hours_spinbox.delete(0, tk.END)
        self.hours_spinbox.insert(0, str(SPINBOX_DEFAULT_HOURS))
        
        hours_label = ttk.Label(
            hours_input_frame,
            text=self.texts["hours"],
            font=(self.korean_font, self.font_size_normal)
        )
        hours_label.pack(side=tk.LEFT, padx=5)
        
        # 분 입력
        minutes_input_frame = ttk.Frame(time_input_frame)
        minutes_input_frame.pack(side=tk.LEFT, padx=PADX_SPINBOX)
        
        self.minutes_spinbox = tk.Spinbox(
            minutes_input_frame,
            from_=SPINBOX_MINUTES_MIN,
            to=SPINBOX_MINUTES_MAX,
            width=SPINBOX_WIDTH,
            font=(self.korean_font, self.font_size_normal),
            validate="key",
            validatecommand=(self.root.register(self._validate_number), "%P"),
            name="minutes_spinbox"  # 접근성: 이름 지정
        )
        self.minutes_spinbox.pack(side=tk.LEFT)
        self.minutes_spinbox.delete(0, tk.END)
        self.minutes_spinbox.insert(0, str(SPINBOX_DEFAULT_MINUTES))
        
        minutes_label = ttk.Label(
            minutes_input_frame,
            text=self.texts["minutes"],
            font=(self.korean_font, self.font_size_normal)
        )
        minutes_label.pack(side=tk.LEFT, padx=5)
        
        # 레거시 호환을 위한 time_entry (분 단위로 변환)
        self.time_entry = None  # 더 이상 사용하지 않음
        
        # 버튼 프레임 (settings_frame 안으로 이동)
        button_frame = ttk.Frame(settings_frame)
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        self.start_button = ttk.Button(
            button_frame, 
            text=self.texts["start_with_shortcut"], 
            command=self._start_prevention,
            style="Accent.TButton"
        )
        self.start_button.pack(side=tk.LEFT, padx=PADX_BUTTON, fill=tk.X, expand=True)
        
        self.stop_button = ttk.Button(
            button_frame, 
            text=self.texts["stop_with_shortcut"], 
            command=self._stop_prevention, 
            state="disabled"
        )
        self.stop_button.pack(side=tk.LEFT, padx=PADX_BUTTON, fill=tk.X, expand=True)
        
        # 시간 업데이트 타이머
        self._schedule_time_update()
        
        # 초기 모드 설정에 따라 시간 설정 활성화/비활성화
        self._on_mode_changed()
        
    def _create_menu_bar(self):
        """메뉴바 생성"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 파일 메뉴
        file_menu = tk.Menu(menubar, tearoff=0, font=(self.korean_font, self.font_size_normal))
        menubar.add_cascade(label=self.texts["menu_file"], menu=file_menu)
        
        file_menu.add_command(
            label=self.texts["start"], 
            command=self._start_prevention,
            accelerator="Ctrl+S"
        )
        file_menu.add_command(
            label=self.texts["menu_file_stop"], 
            command=self._stop_prevention,
            accelerator="Ctrl+X",
            state="disabled"
        )
        # 중지 메뉴 항목 인덱스 저장
        self.menu_stop_index = file_menu.index("end") - 1
        file_menu.add_separator()
        file_menu.add_command(
            label=self.texts["menu_file_exit"], 
            command=self._quit_from_menu,
            accelerator="Ctrl+Q"
        )
        
        # 환경설정 메뉴
        settings_menu = tk.Menu(menubar, tearoff=0, font=(self.korean_font, self.font_size_normal))
        menubar.add_cascade(label=self.texts["menu_settings"], menu=settings_menu)
        
        settings_menu.add_command(
            label=self.texts["menu_settings_language"], 
            command=self._show_settings,
            accelerator="Ctrl+L"
        )
        
        # 도움말 메뉴
        help_menu = tk.Menu(menubar, tearoff=0, font=(self.korean_font, self.font_size_normal))
        menubar.add_cascade(label=self.texts["menu_help"], menu=help_menu)
        
        help_menu.add_command(
            label=self.texts["menu_help_about"], 
            command=self._show_about,
            accelerator="F1"
        )
        
    def _setup_keyboard_shortcuts(self):
        """키보드 단축키 설정"""
        # Ctrl+S: 시작
        self.root.bind("<Control-s>", lambda e: self._start_prevention())
        # Ctrl+X: 중지
        self.root.bind("<Control-x>", lambda e: self._stop_prevention())
        # Ctrl+Q: 종료
        self.root.bind("<Control-q>", lambda e: self._quit_from_menu())
        # Ctrl+L: 환경설정
        self.root.bind("<Control-l>", lambda e: self._show_settings())
        # F1: 제작자 정보
        self.root.bind("<F1>", lambda e: self._show_about())
        # Escape: 창 숨기기
        self.root.bind("<Escape>", lambda e: self._hide_window())
        # Enter: 시작
        self.root.bind("<Return>", lambda e: self._start_prevention())
        
    def _get_total_minutes(self):
        """현재 설정된 시간을 분 단위로 반환"""
        try:
            hours = int(self.hours_spinbox.get() or 0)
            minutes = int(self.minutes_spinbox.get() or 0)
            return hours * 60 + minutes
        except (ValueError, tk.TclError):
            return 0
    
    def _show_settings(self):
        """환경설정 다이얼로그 표시"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title(self.texts["settings_title"])
        settings_window.resizable(False, False)
        settings_window.transient(self.root)
        settings_window.grab_set()
        
        # 먼저 숨김 처리하여 크기 계산
        settings_window.withdraw()
        
        # 메인 프레임
        main_frame = ttk.Frame(settings_window, padding=PADDING_SETTINGS)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 언어 선택 프레임
        lang_frame = ttk.LabelFrame(
            main_frame, 
            text=self.texts["settings_language"], 
            padding=PADDING_LANG_FRAME
        )
        lang_frame.pack(fill=tk.BOTH, expand=True, pady=(0, PADY_BUTTON))
        
        # 언어 변수 생성 (매번 새로 생성하여 충돌 방지)
        lang_var = tk.StringVar(value=self.language)
        
        # 라디오 버튼 컨테이너 - 명시적으로 표시
        radio_container = ttk.Frame(lang_frame)
        radio_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 한국어 라디오 버튼
        lang_ko = ttk.Radiobutton(
            radio_container,
            text="한국어 (Korean)",
            variable=lang_var,
            value=LANGUAGE_KO
        )
        lang_ko.pack(anchor="w", pady=PADY_RADIO, padx=PADX_RADIO)
        
        # 영어 라디오 버튼
        lang_en = ttk.Radiobutton(
            radio_container,
            text="English",
            variable=lang_var,
            value=LANGUAGE_EN
        )
        lang_en.pack(anchor="w", pady=PADY_RADIO, padx=PADX_RADIO)
        
        # 버튼 프레임
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X)
        
        save_button = ttk.Button(
            button_frame,
            text=self.texts["settings_save"],
            command=lambda: self._save_settings(settings_window, lang_var),
            width=BUTTON_WIDTH_SETTINGS
        )
        save_button.pack(side=tk.LEFT, padx=PADX_BUTTON, expand=True)
        
        cancel_button = ttk.Button(
            button_frame,
            text=self.texts["settings_cancel"],
            command=settings_window.destroy,
            width=BUTTON_WIDTH_SETTINGS
        )
        cancel_button.pack(side=tk.LEFT, padx=PADX_BUTTON, expand=True)
        
        # 창 크기 계산 및 중앙 정렬
        settings_window.update_idletasks()
        width = settings_window.winfo_reqwidth()
        height = settings_window.winfo_reqheight()
        screen_width = settings_window.winfo_screenwidth()
        screen_height = settings_window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        settings_window.geometry(f"{width}x{height}+{x}+{y}")
        
        # 창 표시
        settings_window.deiconify()
        
        # 접근성: 포커스 설정
        save_button.focus_set()
        settings_window.bind("<Return>", lambda e: self._save_settings(settings_window, lang_var))
        settings_window.bind("<Escape>", lambda e: settings_window.destroy())
        
    def _save_settings(self, settings_window, lang_var):
        """설정 저장"""
        new_language = lang_var.get()
        logger.info(f"Saving language: {new_language}")
        
        # 언어 설정 업데이트
        self.config[CONFIG_KEY_LANGUAGE] = new_language
        
        # 설정 파일 저장
        if save_config(self.config):
            logger.info(f"Config saved successfully: {self.config}")
            messagebox.showinfo(
                self.texts["settings_title"],
                self.texts["settings_restart_required"]
            )
            settings_window.destroy()
            # 프로그램 재시작 안내
            if messagebox.askyesno(
                self.texts["menu_file_exit"],
                self.texts["exit_confirm"] + "\n" + self.texts["settings_restart_required"]
            ):
                self._quit_application()
        else:
            logger.error("Failed to save config")
            messagebox.showerror(ERROR_DIALOG_TITLE, "Failed to save settings.")
    
    def _show_about(self):
        """제작자 정보 다이얼로그 표시"""
        about_window = tk.Toplevel(self.root)
        about_window.title(self.texts["about_title"])
        about_window.resizable(False, False)
        about_window.transient(self.root)
        about_window.grab_set()
        
        # 먼저 숨김 처리하여 크기 계산
        about_window.withdraw()
        
        # 메인 프레임
        main_frame = ttk.Frame(about_window, padding=PADDING_ABOUT)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 제목
        title_label = ttk.Label(
            main_frame, 
            text=self.texts["title"], 
            font=(self.korean_font, FONT_SIZE_ABOUT_TITLE, "bold")
        )
        title_label.pack(pady=PADY_TITLE)
        
        # 정보 프레임
        info_frame = ttk.Frame(main_frame)
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        # 이름
        name_label = ttk.Label(
            info_frame, 
            text=f"{self.texts['about_name']} {AUTHOR_NAME}", 
            font=(self.korean_font, self.font_size_normal)
        )
        name_label.pack(pady=5, anchor="w")
        
        # 웹사이트 (클릭 가능)
        website_frame = ttk.Frame(info_frame)
        website_frame.pack(pady=5, fill=tk.X)
        
        website_label_text = ttk.Label(
            website_frame, 
            text=f"{self.texts['about_author']} ", 
            font=(self.korean_font, self.font_size_normal)
        )
        website_label_text.pack(side=tk.LEFT)
        
        website_link = tk.Label(
            website_frame, 
            text=AUTHOR_WEBSITE, 
            font=(self.korean_font, self.font_size_normal),
            fg="blue",
            cursor="hand2"
        )
        website_link.pack(side=tk.LEFT)
        website_link.bind("<Button-1>", lambda e: webbrowser.open(AUTHOR_WEBSITE))
        website_link.bind("<Enter>", lambda e: website_link.config(fg="darkblue", underline=True))
        website_link.bind("<Leave>", lambda e: website_link.config(fg="blue", underline=False))
        
        # Buy Me a Coffee 링크
        coffee_frame = ttk.Frame(info_frame)
        coffee_frame.pack(pady=5, fill=tk.X)
        
        coffee_link = tk.Label(
            coffee_frame,
            text="☕ " + self.texts["buy_me_coffee"],
            font=(self.korean_font, self.font_size_normal),
            fg="#FF813F",  # Buy Me a Coffee 브랜드 컬러
            cursor="hand2"
        )
        coffee_link.pack(side=tk.LEFT)
        coffee_link.bind("<Button-1>", lambda e: webbrowser.open(BUY_ME_COFFEE_URL))
        coffee_link.bind("<Enter>", lambda e: coffee_link.config(fg="#FF6B1A", underline=True))
        coffee_link.bind("<Leave>", lambda e: coffee_link.config(fg="#FF813F", underline=False))
        
        # 버전 정보
        version_label = ttk.Label(
            info_frame, 
            text=f"{self.texts['about_version']} {VERSION}", 
            font=(self.korean_font, self.font_size_normal)
        )
        version_label.pack(pady=5, anchor="w")
        
        # Python 버전 (선택사항)
        python_version = platform.python_version()
        python_label = ttk.Label(
            info_frame, 
            text=f"Python: {python_version}", 
            font=(self.korean_font, FONT_SIZE_PYTHON_VERSION)
        )
        python_label.pack(pady=PADY_TIME, anchor="w")
        
        # 닫기 버튼
        close_button = ttk.Button(
            main_frame, 
            text=self.texts["about_close"], 
            command=about_window.destroy,
            width=BUTTON_WIDTH_ABOUT
        )
        close_button.pack(pady=PADY_ABOUT)
        
        # 창 크기 계산 및 중앙 정렬
        about_window.update_idletasks()
        width = about_window.winfo_reqwidth()
        height = about_window.winfo_reqheight()
        screen_width = about_window.winfo_screenwidth()
        screen_height = about_window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        about_window.geometry(f"{width}x{height}+{x}+{y}")
        
        # 창 표시
        about_window.deiconify()
        
        # 접근성: 포커스 설정
        close_button.focus_set()
        about_window.bind("<Return>", lambda e: about_window.destroy())
        about_window.bind("<Escape>", lambda e: about_window.destroy())
        
    def _quit_from_menu(self):
        """메뉴에서 종료"""
        if messagebox.askokcancel(self.texts["menu_file_exit"], self.texts["exit_confirm"]):
            self._quit_application()
        
    def _schedule_time_update(self):
        """시간 표시 업데이트 스케줄"""
        self._update_time_display()
        if self.root:
            self.root.after(TIME_UPDATE_INTERVAL_MS, self._schedule_time_update)
            
    def _start_prevention(self):
        """절전 모드 방지 시작 (모드에 따라)"""
        selected_mode = self.mode_var.get()
        
        if selected_mode == self.texts["mode_timed"]:
            # 설정한 시간 동안 모드
            try:
                minutes = self._get_total_minutes()
                if minutes <= 0:
                    messagebox.showerror(ERROR_DIALOG_TITLE, self.texts["error_time_min"])
                    return
                self.start(minutes)
            except (ValueError, AttributeError) as e:
                logger.error(f"Invalid time input: {e}")
                messagebox.showerror(ERROR_DIALOG_TITLE, self.texts["error_invalid_number"])
                return
        else:
            # 무제한 모드
            self.start()
        
        self._update_ui()
        self._update_tray_menu()
        self._update_tray_icon()
    
    def _start_with_time(self):
        """설정된 시간으로 시작 (레거시 호환)"""
        self._start_prevention()
            
    def _hide_window(self):
        """창 숨기기 (트레이로 최소화)"""
        self.root.withdraw()
        
    def run_tray(self):
        """트레이 아이콘 실행"""
        if self.tray_icon:
            self.tray_icon.run()
            
    def run_gui(self):
        """GUI 실행"""
        if self.root:
            self.root.mainloop()

def main():
    preventer = StayAwake()
    preventer.create_gui()
    preventer.create_tray_icon()
    
    # 트레이 아이콘을 별도 스레드에서 실행
    tray_thread = threading.Thread(target=preventer.run_tray, daemon=True)
    tray_thread.start()
    
    # GUI 실행
    preventer.run_gui()

if __name__ == "__main__":
    main()

