# PyInstaller spec 파일을 생성하는 스크립트
# 더 세밀한 제어가 필요할 때 사용

import PyInstaller.__main__

import os

# 프로젝트 루트로 이동
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PyInstaller.__main__.run([
    'src/main.py',
    '--onefile',
    '--windowed',
    '--name=StayAwake',
    '--hidden-import=pystray',
    '--hidden-import=PIL',
    '--hidden-import=PIL._tkinter_finder',
    '--collect-all=pystray',
    '--collect-all=PIL',
    '--noconfirm',
])

