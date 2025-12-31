@echo off
chcp 65001 >nul
echo 빌드 파일 정리 스크립트
echo.
echo 실행 중인 StayAwake.exe를 종료하세요.
echo.
pause

echo 기존 빌드 파일 삭제 중...
if exist build (
    echo build 폴더 삭제 중...
    rmdir /s /q build
)
if exist dist (
    echo dist 폴더의 파일 삭제 중...
    taskkill /f /im StayAwake.exe >nul 2>&1
    timeout /t 2 /nobreak >nul
    del /f /q dist\*.* 2>nul
    rmdir /s /q dist 2>nul
)
if exist StayAwake.spec (
    echo spec 파일 삭제 중...
    del /f /q StayAwake.spec
)
if exist __pycache__ (
    echo __pycache__ 폴더 삭제 중...
    rmdir /s /q __pycache__
)

echo.
echo 정리 완료!
echo.
pause

