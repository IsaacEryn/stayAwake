# Translation Files / 번역 파일

This directory contains language translation files for StayAwake.

이 디렉토리에는 StayAwake의 언어 번역 파일이 포함되어 있습니다.

---

## For Translators / 번역자를 위해

### How to Contribute / 기여 방법

1. **Edit JSON files** - Each language has its own JSON file (e.g., `ko.json`, `en.json`)
1. **JSON 파일 편집** - 각 언어는 자체 JSON 파일을 가집니다 (예: `ko.json`, `en.json`)

2. **Keep all keys** - Make sure all translation keys exist in your language file
2. **모든 키 유지** - 언어 파일에 모든 번역 키가 있는지 확인하세요

3. **Follow the format** - Use the same structure as existing files
3. **형식 따르기** - 기존 파일과 동일한 구조 사용

4. **Test your changes** - Run `scripts/sync_locales.py` to update the code
4. **변경사항 테스트** - `scripts/sync_locales.py`를 실행하여 코드 업데이트

### Adding a New Language / 새 언어 추가

1. Create a new JSON file: `locales/[language_code].json`
1. 새 JSON 파일 생성: `locales/[language_code].json`

2. Copy the structure from `en.json` and translate all values
2. `en.json`의 구조를 복사하고 모든 값을 번역

3. Run `scripts/sync_locales.py` to update the code
3. `scripts/sync_locales.py`를 실행하여 코드 업데이트

4. Update language detection in `src/main.py` if needed
4. 필요시 `src/main.py`의 언어 감지 업데이트

### Translation Keys / 번역 키

All translation keys must be present in every language file. Missing keys will cause errors.

모든 언어 파일에 모든 번역 키가 있어야 합니다. 누락된 키는 오류를 발생시킵니다.

**Required keys / 필수 키:**
- `app_title`, `title`
- `status_active`, `status_inactive`
- `remaining_time`, `remaining_time_unlimited`, `remaining_time_expired`
- `mode`, `mode_timed`, `mode_unlimited`
- `start`, `stop`, `start_with_shortcut`, `stop_with_shortcut`
- `menu_file`, `menu_settings`, `menu_help`
- `tray_open`, `tray_start`, `tray_stop`, `tray_exit`
- `about_title`, `about_name`, `about_author`, `about_version`
- `settings_title`, `settings_language`, `settings_save`, `settings_cancel`
- `error_time_min`, `error_invalid_number`
- `exit_confirm`, `timer_expired`
- And more... (see existing files for complete list)
- 그리고 더... (전체 목록은 기존 파일 참조)

### File Format / 파일 형식

```json
{
  "key": "translated text",
  "another_key": "another translated text"
}
```

- Use UTF-8 encoding
- UTF-8 인코딩 사용
- Use double quotes for keys and strings
- 키와 문자열에 큰따옴표 사용
- Keep JSON valid (check with a JSON validator)
- JSON 유효성 유지 (JSON 검증기로 확인)

---

## For Developers / 개발자를 위해

### Build Process / 빌드 프로세스

1. JSON files in `locales/` are edited by translators
1. 번역자가 `locales/`의 JSON 파일 편집

2. `scripts/sync_locales.py` converts JSON to Python dict
2. `scripts/sync_locales.py`가 JSON을 Python dict로 변환

3. Generated `src/_languages.py` is used by `src/main.py`
3. 생성된 `src/_languages.py`가 `src/main.py`에서 사용됨

4. No runtime file I/O - all translations are embedded in the code
4. 런타임 파일 I/O 없음 - 모든 번역이 코드에 포함됨

### Sync Script / 동기화 스크립트

Run `scripts/sync_locales.py` to update `src/_languages.py`:

`src/_languages.py`를 업데이트하려면 `scripts/sync_locales.py` 실행:

```bash
py scripts/sync_locales.py
```

This script:
- Reads all JSON files from `locales/`
- Validates JSON structure
- Generates `src/_languages.py` with LANGUAGES dict
- Reports any missing keys

이 스크립트는:
- `locales/`의 모든 JSON 파일 읽기
- JSON 구조 검증
- LANGUAGES dict가 포함된 `src/_languages.py` 생성
- 누락된 키 보고

---

## Current Languages / 현재 언어

- **ko** (한국어) - `ko.json`
- **en** (English) - `en.json`

---

## Questions? / 질문이 있으신가요?

See [CONTRIBUTING.md](../CONTRIBUTING.md) for more information on contributing.

기여에 대한 자세한 내용은 [CONTRIBUTING.md](../CONTRIBUTING.md)를 참조하세요.

