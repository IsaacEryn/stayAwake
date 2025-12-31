# Release Checklist / 릴리즈 체크리스트

## Pre-Release / 릴리즈 전

### Build / 빌드
- [ ] Verify translation files are up-to-date in `locales/`
- [ ] Run `py scripts\sync_locales.py` to sync translations (or let build.bat do it)
- [ ] Run `scripts\build.bat` to create fresh executable
- [ ] Verify `dist\StayAwake.exe` exists and is up-to-date
- [ ] Test the executable on a clean Windows system (without Python installed)
- [ ] Verify all features work correctly:
  - [ ] GUI launches properly
  - [ ] Timed mode works
  - [ ] Unlimited mode works
  - [ ] System tray icon appears
  - [ ] Language switching works
  - [ ] Keyboard shortcuts work
  - [ ] Sleep prevention actually works

### Code Quality / 코드 품질
- [ ] All code changes committed
- [ ] No debug code or print statements (use logging)
- [ ] Version number updated in `src/main.py` (VERSION constant)
- [ ] README.md is up-to-date
- [ ] LICENSE file is present

### Documentation / 문서
- [ ] README.md reviewed and updated
- [ ] Release notes prepared (see RELEASE_NOTES_TEMPLATE.md)
- [ ] Screenshots updated (if applicable)

### Testing / 테스트
- [ ] Tested on Windows 10
- [ ] Tested on Windows 11
- [ ] Tested with different screen resolutions
- [ ] Tested with different language settings
- [ ] No critical bugs or crashes

## Release / 릴리즈

### GitHub Release / GitHub 릴리즈
- [ ] Create a new release on GitHub
- [ ] Tag version (e.g., `v1.0.0`)
- [ ] Upload `dist\StayAwake.exe` as release asset
- [ ] Add release notes (copy from RELEASE_NOTES_TEMPLATE.md)
- [ ] Mark as "Latest release" if this is the newest version
- [ ] Publish the release

### Post-Release / 릴리즈 후
- [ ] Verify download link works in README.md
- [ ] Test download and execution from GitHub Releases
- [ ] Update any external documentation or websites
- [ ] Announce release (if applicable)

---

## Quick Release Command / 빠른 릴리즈 명령어

```bash
# 1. Build
scripts\build.bat

# 2. Test the executable
dist\StayAwake.exe

# 3. Create GitHub release manually or use GitHub CLI:
gh release create v1.0.0 dist\StayAwake.exe --title "StayAwake v1.0.0" --notes "Release notes here"
```

