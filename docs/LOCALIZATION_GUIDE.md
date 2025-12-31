# Localization Guide / 현지화 가이드

This document explains how to add or improve translations for StayAwake.

이 문서는 StayAwake의 번역을 추가하거나 개선하는 방법을 설명합니다.

---

## Current Structure / 현재 구조

### Option 1: Inline Dictionary (Current) / 옵션 1: 인라인 딕셔너리 (현재)

Languages are defined in `src/main.py` as a dictionary:

언어는 `src/main.py`에 딕셔너리로 정의되어 있습니다:

```python
LANGUAGES = {
    "ko": { "key": "한국어 텍스트" },
    "en": { "key": "English text" }
}
```

**Pros / 장점:**
- Simple, no file I/O
- Simple, 파일 I/O 없음
- All code in one place
- 모든 코드가 한 곳에
- Fast loading
- 빠른 로딩

**Cons / 단점:**
- Harder for non-developers to contribute
- 개발자가 아닌 사람들의 기여가 어려움
- Code file becomes large
- 코드 파일이 커짐
- Mixing code and content
- 코드와 콘텐츠가 혼재

### Option 2: Separate JSON Files / 옵션 2: 별도 JSON 파일

Languages stored in `locales/` directory:

언어를 `locales/` 디렉토리에 저장:

```
locales/
├── ko.json
├── en.json
└── README.md
```

**Pros / 장점:**
- Easy for translators (no code knowledge needed)
- 번역자에게 쉬움 (코드 지식 불필요)
- Clean separation of code and content
- 코드와 콘텐츠의 깔끔한 분리
- Easy to add new languages
- 새 언어 추가가 쉬움

**Cons / 단점:**
- Requires file I/O at startup
- 시작 시 파일 I/O 필요
- Need to ensure files are included in PyInstaller build
- PyInstaller 빌드에 파일 포함 필요
- Slightly more complex code
- 약간 더 복잡한 코드

---

## Recommendation / 권장사항

For a **lightweight toy project** that wants to **encourage contributions**, I recommend:

**경량 토이 프로젝트**이면서 **기여를 장려**하려면 다음을 권장합니다:

### Hybrid Approach / 하이브리드 접근

**Keep current structure BUT add a helper script for translators:**

**현재 구조를 유지하되 번역자를 위한 헬퍼 스크립트 추가:**

1. Keep `LANGUAGES` dict in `main.py` (for simplicity)
2. Create `locales/` directory with JSON files (for easy editing)
3. Add a script to sync between JSON and Python dict
4. Translators edit JSON files
5. Script converts JSON to Python dict format

1. `main.py`에 `LANGUAGES` 딕셔너리 유지 (단순함)
2. `locales/` 디렉토리에 JSON 파일 생성 (쉬운 편집)
3. JSON과 Python 딕셔너리 간 동기화 스크립트 추가
4. 번역자는 JSON 파일 편집
5. 스크립트가 JSON을 Python 딕셔너리 형식으로 변환

**Benefits / 이점:**
- ✅ Simple for developers (dict in code)
- ✅ 개발자에게 단순함 (코드의 딕셔너리)
- ✅ Easy for translators (JSON files)
- ✅ 번역자에게 쉬움 (JSON 파일)
- ✅ No runtime file I/O (faster)
- ✅ 런타임 파일 I/O 없음 (더 빠름)
- ✅ PyInstaller works without extra config
- ✅ 추가 설정 없이 PyInstaller 작동

---

## Implementation / 구현

### Step 1: Create locales directory / 1단계: locales 디렉토리 생성

```
locales/
├── ko.json
├── en.json
└── README.md
```

### Step 2: Create sync script / 2단계: 동기화 스크립트 생성

`scripts/sync_locales.py` - Converts JSON to Python dict

### Step 3: Update build process / 3단계: 빌드 프로세스 업데이트

Run sync script before building

빌드 전에 동기화 스크립트 실행

---

## Alternative: Full JSON Approach / 대안: 완전한 JSON 접근

If you want full separation, use JSON files and load at runtime:

완전한 분리를 원하면 JSON 파일을 사용하고 런타임에 로드:

```python
def load_languages():
    """Load language files from locales directory"""
    languages = {}
    locales_dir = get_locales_path()  # Handle PyInstaller
    for lang_file in os.listdir(locales_dir):
        if lang_file.endswith('.json'):
            lang_code = lang_file[:-5]  # Remove .json
            with open(os.path.join(locales_dir, lang_file), 'r', encoding='utf-8') as f:
                languages[lang_code] = json.load(f)
    return languages
```

**Note**: Need to configure PyInstaller to include `locales/` directory.

**참고**: PyInstaller가 `locales/` 디렉토리를 포함하도록 설정 필요.

---

## Implementation Status / 구현 상태

**✅ IMPLEMENTED: Hybrid Approach / 구현 완료: 하이브리드 방식**

The hybrid approach has been implemented:

하이브리드 방식이 구현되었습니다:

1. ✅ JSON files in `locales/` directory
2. ✅ `scripts/sync_locales.py` sync script
3. ✅ Auto-generated `src/_languages.py`
4. ✅ `src/main.py` imports from `_languages.py`
5. ✅ Build script runs sync automatically

### Current Structure / 현재 구조

```
locales/
├── ko.json          # Korean translations
├── en.json          # English translations
└── README.md        # Translation guide

src/
├── main.py          # Imports LANGUAGES from _languages.py
└── _languages.py    # Auto-generated (gitignored)

scripts/
└── sync_locales.py  # Converts JSON to Python dict
```

### How It Works / 작동 방식

1. **Translators edit JSON files** in `locales/`
2. **번역자가 `locales/`의 JSON 파일 편집**

3. **Run sync script**: `py scripts/sync_locales.py`
4. **동기화 스크립트 실행**: `py scripts/sync_locales.py`

5. **Generated `src/_languages.py`** is used by `main.py`
6. **생성된 `src/_languages.py`**가 `main.py`에서 사용됨

7. **No runtime file I/O** - all translations embedded
8. **런타임 파일 I/O 없음** - 모든 번역이 포함됨

### Benefits / 이점

- ✅ Easy for translators (JSON files, no code)
- ✅ 번역자에게 쉬움 (JSON 파일, 코드 불필요)
- ✅ Fast runtime (no file I/O)
- ✅ 빠른 런타임 (파일 I/O 없음)
- ✅ Simple for developers (dict in code)
- ✅ 개발자에게 단순함 (코드의 dict)
- ✅ PyInstaller works without extra config
- ✅ 추가 설정 없이 PyInstaller 작동

See [locales/README.md](../locales/README.md) for translation guide.

번역 가이드는 [locales/README.md](../locales/README.md)를 참조하세요.

