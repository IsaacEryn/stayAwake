# StayAwake

<div align="center">

**English** | [한국어](#한국어)

A Windows application to prevent sleep mode and screen saver activation. Similar to Mac's Amphetamine.

[![Windows](https://img.shields.io/badge/Windows-0078D6?style=flat&logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![Python](https://img.shields.io/badge/Python-3.7+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## English

### Overview

StayAwake is a lightweight Windows utility that prevents your computer from entering sleep mode or activating the screen saver. It's perfect for long-running tasks, presentations, or any situation where you need to keep your system awake.

### Features

- ✅ GUI support with intuitive interface
- ✅ Timed or unlimited sleep prevention
- ✅ Portable executable (no installation required)
- ✅ System tray icon for easy access
- ✅ Continues running in system tray when window is closed
- ✅ Multi-language support (English/Korean)

---

## 한국어

### 개요

StayAwake는 Windows 컴퓨터가 절전 모드로 전환되거나 화면 보호기가 활성화되는 것을 방지하는 경량 유틸리티입니다. 장시간 실행되는 작업, 프레젠테이션, 또는 시스템을 계속 깨어있게 해야 하는 모든 상황에 적합합니다.

### 기능

- ✅ 직관적인 인터페이스를 가진 GUI 지원
- ✅ 시간 설정 또는 무제한 절전 모드 방지
- ✅ 포터블 실행 파일 (설치 불필요)
- ✅ 쉬운 접근을 위한 시스템 트레이 아이콘
- ✅ 창을 닫아도 시스템 트레이에서 계속 실행
- ✅ 다국어 지원 (영어/한국어)

---

## 📥 For Users / 사용자용

### Download / 다운로드

Download the latest release from the [Releases](../../releases) page.

최신 릴리즈는 [Releases](../../releases) 페이지에서 다운로드하세요.

### Installation / 설치

**No installation required!** Simply download `StayAwake.exe` and run it.

**설치 불필요!** `StayAwake.exe`를 다운로드하여 실행하기만 하면 됩니다.

### Usage / 사용법

#### English

1. Launch `StayAwake.exe`
2. Select a mode:
   - **Timed mode**: Set hours and minutes, then click "Start"
   - **Unlimited mode**: Click "Start" to keep the system awake indefinitely
3. Click "Stop" to disable sleep prevention at any time
4. Close the window to minimize to system tray
5. Right-click the tray icon to access the menu

**Keyboard Shortcuts:**
- `Ctrl+S`: Start
- `Ctrl+X`: Stop
- `Ctrl+Q`: Exit
- `Ctrl+L`: Settings
- `F1`: About
- `Esc`: Hide window

#### 한국어

1. `StayAwake.exe` 실행
2. 모드 선택:
   - **설정한 시간 동안**: 시간과 분을 설정한 후 "시작" 클릭
   - **무제한**: "시작" 클릭하여 무기한으로 시스템을 깨어있게 유지
3. 언제든지 "중지" 버튼으로 절전 모드 방지 해제
4. 창을 닫으면 시스템 트레이로 최소화
5. 트레이 아이콘을 우클릭하여 메뉴 접근

**키보드 단축키:**
- `Ctrl+S`: 시작
- `Ctrl+X`: 중지
- `Ctrl+Q`: 종료
- `Ctrl+L`: 환경설정
- `F1`: 제작자 정보
- `Esc`: 창 숨기기

### Language Settings / 언어 설정

The application automatically detects your system language. You can change the language in Settings (Ctrl+L).

애플리케이션은 시스템 언어를 자동으로 감지합니다. 환경설정(Ctrl+L)에서 언어를 변경할 수 있습니다.

---

## 👨‍💻 For Developers / 개발자용

### Requirements / 요구사항

- Python 3.7 or higher
- Windows 10/11
- Required packages: See `requirements.txt`

### Development Setup / 개발 환경 설정

#### English

1. Clone the repository:
```bash
git clone https://github.com/yourusername/stayAwake.git
cd stayAwake
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
py src/main.py
```
or
```bash
python src/main.py
```

**Note**: On Windows, using the `py` command is recommended.

#### 한국어

1. 저장소 클론:
```bash
git clone https://github.com/yourusername/stayAwake.git
cd stayAwake
```

2. 의존성 설치:
```bash
pip install -r requirements.txt
```

3. 애플리케이션 실행:
```bash
py src/main.py
```
또는
```bash
python src/main.py
```

**참고**: Windows에서는 `py` 명령어 사용을 권장합니다.

### Building / 빌드

#### Method 1: Using build.bat (Recommended) / 방법 1: build.bat 사용 (권장)

**English:**

Run the build script from the project root:
```bash
scripts\build.bat
```

This script automatically:
- Checks and installs PyInstaller if needed
- Verifies required packages
- Creates a single executable file with all dependencies

**한국어:**

프로젝트 루트에서 빌드 스크립트 실행:
```bash
scripts\build.bat
```

이 스크립트는 자동으로:
- PyInstaller 설치 확인 및 설치
- 필수 패키지 확인
- 모든 의존성을 포함한 단일 실행 파일 생성

#### Method 2: Manual Build / 방법 2: 수동 빌드

**English:**

1. Install PyInstaller:
```bash
pip install pyinstaller
```

2. Build the executable:
```bash
pyinstaller --onefile --windowed --name="StayAwake" --hidden-import=pystray --hidden-import=PIL --collect-all=pystray --collect-all=PIL src/main.py
```

The executable will be created in `dist/StayAwake.exe`.

**한국어:**

1. PyInstaller 설치:
```bash
pip install pyinstaller
```

2. 실행 파일 빌드:
```bash
pyinstaller --onefile --windowed --name="StayAwake" --hidden-import=pystray --hidden-import=PIL --collect-all=pystray --collect-all=PIL src/main.py
```

실행 파일은 `dist/StayAwake.exe`에 생성됩니다.

### Project Structure / 프로젝트 구조

```
.
├── src/                  # Source code / 소스 코드
│   └── main.py          # Main application / 메인 애플리케이션
├── scripts/              # Build scripts / 빌드 스크립트
│   ├── build.bat        # Automated build script / 자동 빌드 스크립트
│   ├── build_spec.py    # PyInstaller spec generator / PyInstaller spec 생성기
│   └── clean_build.bat  # Clean build artifacts / 빌드 아티팩트 정리
├── dist/                 # Built executables (generated) / 빌드된 실행 파일 (생성됨)
├── build/                # Build temporary files (generated) / 빌드 임시 파일 (생성됨)
├── requirements.txt      # Python dependencies / Python 의존성
├── README.md             # Project documentation / 프로젝트 문서
└── LICENSE               # License / 라이선스
```

### Code Quality / 코드 품질

- ✅ Logging module for debugging
- ✅ Specific exception handling
- ✅ Constants for magic numbers and strings
- ✅ Multi-language support (i18n)

### Contributing / 기여하기

Contributions are welcome! Please feel free to submit a Pull Request.

기여를 환영합니다! Pull Request를 자유롭게 제출해주세요.

**Easy way to contribute: Translation!**

**쉬운 기여 방법: 번역!**

You can help translate StayAwake without coding knowledge:

코딩 지식 없이도 StayAwake 번역에 도움을 줄 수 있습니다:

1. Edit JSON files in `locales/` directory
2. `locales/` 디렉토리의 JSON 파일 편집
3. Run `py scripts/sync_locales.py` to update
4. `py scripts/sync_locales.py` 실행하여 업데이트
5. Submit a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) and [locales/README.md](locales/README.md) for details.

자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)와 [locales/README.md](locales/README.md)를 참조하세요.

**Code contributions:**

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. **Sync translations first**: `py scripts/sync_locales.py`
4. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
5. Push to the branch (`git push origin feature/AmazingFeature`)
6. Open a Pull Request

---

## ⚠️ Notes / 주의사항

### English

- This program is **Windows-only**
- Sleep prevention only works while the program is running
- Sleep prevention is automatically disabled when the program exits
- The program uses Windows API `SetThreadExecutionState` to prevent sleep

### 한국어

- 이 프로그램은 **Windows 전용**입니다
- 절전 모드 방지는 프로그램이 실행 중일 때만 작동합니다
- 프로그램 종료 시 절전 모드 방지가 자동으로 해제됩니다
- 프로그램은 Windows API `SetThreadExecutionState`를 사용하여 절전을 방지합니다

---

## 📚 Documentation / 문서

### For Users / 사용자용
- [README.md](README.md) - Project overview and usage guide
- [README.md](README.md) - 프로젝트 개요 및 사용 가이드

### For Developers / 개발자용
- [CONTRIBUTING.md](CONTRIBUTING.md) - How to contribute to this project
- [CONTRIBUTING.md](CONTRIBUTING.md) - 프로젝트 기여 방법
- [TODO.md](TODO.md) - Planned work and help wanted
- [TODO.md](TODO.md) - 계획된 작업 및 도움 요청
- [ROADMAP.md](ROADMAP.md) - Long-term vision and milestones
- [ROADMAP.md](ROADMAP.md) - 장기 비전 및 마일스톤
- [AI_GUIDE.md](AI_GUIDE.md) - Guide for AI tools and code assistants
- [AI_GUIDE.md](AI_GUIDE.md) - AI 도구 및 코드 어시스턴트 가이드

### For Maintainers / 유지보수 담당자용
- [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md) - Release preparation checklist
- [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md) - 릴리즈 준비 체크리스트
- [RELEASE_NOTES_TEMPLATE.md](RELEASE_NOTES_TEMPLATE.md) - Release notes template
- [RELEASE_NOTES_TEMPLATE.md](RELEASE_NOTES_TEMPLATE.md) - 릴리즈 노트 템플릿

---

## 📄 License / 라이선스

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

이 프로젝트는 MIT 라이선스 하에 있습니다 - 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

---

## 👤 Author / 제작자

**Isaac Kwon**

- Website: [codeslog.com](https://www.codeslog.com)
- Buy Me a Coffee: [buymeacoffee.com/isaaceryn](https://buymeacoffee.com/isaaceryn)

---

<div align="center">

Made with ❤️ for Windows users

</div>
