@echo off
chcp 65001 >nul
echo StayAwake 빌드 스크립트
echo.

REM PyInstaller 설치 확인
py -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo PyInstaller가 설치되어 있지 않습니다. 설치 중...
    py -m pip install pyinstaller
)

REM 필수 패키지 설치 확인
py -m pip show pystray >nul 2>&1
if errorlevel 1 (
    echo 필수 패키지 설치 중...
    py -m pip install -r ..\requirements.txt
)

REM 번역 파일 동기화
echo 번역 파일 동기화 중...
cd ..
py scripts\sync_locales.py
if errorlevel 1 (
    echo 번역 파일 동기화 실패!
    pause
    exit /b 1
)
cd scripts

REM 빌드 디렉토리 정리
echo 기존 빌드 파일 정리 중...
echo 실행 중인 StayAwake.exe를 종료합니다...
taskkill /f /im StayAwake.exe >nul 2>&1
timeout /t 2 /nobreak >nul

if exist build rmdir /s /q build
if exist dist (
    echo dist 폴더의 파일 삭제 중...
    del /f /q dist\*.* 2>nul
    rmdir /s /q dist 2>nul
)
if exist StayAwake.spec del /f /q StayAwake.spec 2>nul
timeout /t 1 /nobreak >nul

echo.
echo 실행 파일 생성 중...
echo 모든 의존성을 포함한 단일 실행 파일을 생성합니다...
echo.

REM PyInstaller로 단일 실행 파일 생성
REM --onefile: 단일 실행 파일로 생성
REM --windowed: 콘솔 창 없이 GUI만 표시
REM --name: 실행 파일 이름
REM --hidden-import: 숨겨진 import 명시적으로 포함
REM --collect-all: 모든 서브모듈 포함
cd ..
py -m PyInstaller --onefile ^
    --windowed ^
    --name="StayAwake" ^
    --hidden-import=pystray ^
    --hidden-import=PIL ^
    --hidden-import=PIL._tkinter_finder ^
    --collect-all=pystray ^
    --collect-all=PIL ^
    --noconfirm ^
    src\main.py
cd scripts

if errorlevel 1 (
    echo.
    echo 빌드 실패!
    echo 오류를 확인하고 다시 시도하세요.
    pause
    exit /b 1
)

echo.
echo ========================================
echo 빌드 완료!
echo ========================================
echo.
echo 실행 파일 위치: dist\StayAwake.exe
echo.
echo 이 파일은 Python이나 다른 의존성 설치 없이
echo 독립적으로 실행할 수 있습니다.
echo.
echo 파일을 원하는 위치로 복사하여 사용하세요.
echo.
pause

