# Contributing to StayAwake / StayAwake 기여하기

Thank you for your interest in contributing to StayAwake! This document provides guidelines and instructions for contributing.

StayAwake에 기여하고자 하는 관심에 감사드립니다! 이 문서는 기여를 위한 가이드라인과 지침을 제공합니다.

---

## English

### How to Contribute / 기여 방법

There are many ways to contribute to StayAwake:

StayAwake에 기여하는 방법은 여러 가지가 있습니다:

1. **Report Bugs / 버그 신고**: Found a bug? Open an issue!
2. **Suggest Features / 기능 제안**: Have an idea? Share it in an issue!
3. **Submit Code / 코드 제출**: Fix bugs or add features via Pull Requests
4. **Improve Documentation / 문서 개선**: Help improve README, comments, etc.
5. **Translate / 번역**: Help translate the application to more languages (see [locales/README.md](locales/README.md))

1. **버그 신고**: 버그를 발견하셨나요? 이슈를 열어주세요!
2. **기능 제안**: 아이디어가 있으신가요? 이슈에서 공유해주세요!
3. **코드 제출**: 버그 수정이나 기능 추가를 Pull Request로 제출
4. **문서 개선**: README, 주석 등을 개선하는 데 도움
5. **번역**: 애플리케이션을 더 많은 언어로 번역하는 데 도움 ([locales/README.md](locales/README.md) 참조)

### Development Setup / 개발 환경 설정

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/stayAwake.git
   cd stayAwake
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Sync translation files** (required before running)
   ```bash
   py scripts/sync_locales.py
   ```
   This generates `src/_languages.py` from JSON files in `locales/`.

4. **Run the application**
   ```bash
   py src/main.py
   ```

4. **Make your changes**

5. **Test your changes**
   - Test on Windows 10/11
   - Verify all features work
   - Check for any errors

6. **Submit a Pull Request**
   - Create a new branch: `git checkout -b feature/your-feature-name`
   - Commit your changes: `git commit -m "Add your feature"`
   - Push to your fork: `git push origin feature/your-feature-name`
   - Open a Pull Request on GitHub

### Code Style / 코드 스타일

- Follow PEP 8 Python style guide
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and small
- Use logging instead of print statements
- Handle exceptions specifically (avoid bare `except:`)

### Commit Messages / 커밋 메시지

Write clear, descriptive commit messages:

명확하고 설명적인 커밋 메시지를 작성하세요:

**Good / 좋은 예:**
```
Add dark mode support
Fix timer expiration notification
Improve error handling in config loading
```

**Bad / 나쁜 예:**
```
fix
update
changes
```

### Pull Request Guidelines / Pull Request 가이드라인

- **Keep PRs focused**: One feature or bug fix per PR
- **Describe changes**: Explain what and why
- **Test thoroughly**: Make sure everything works
- **Update documentation**: Update README if needed
- **Follow the checklist**: Check items in PR description

- **PR은 집중적으로**: PR당 하나의 기능이나 버그 수정
- **변경사항 설명**: 무엇을 왜 변경했는지 설명
- **충분히 테스트**: 모든 것이 작동하는지 확인
- **문서 업데이트**: 필요시 README 업데이트
- **체크리스트 따르기**: PR 설명의 항목 확인

### What to Contribute / 기여할 수 있는 것들

#### For Beginners / 초보자를 위한 것들

- Fix typos in documentation
- Improve code comments
- Add more examples
- Test on different systems
- Report bugs

- 문서의 오타 수정
- 코드 주석 개선
- 더 많은 예제 추가
- 다양한 시스템에서 테스트
- 버그 신고

#### For Experienced Developers / 경험 많은 개발자를 위한 것들

- Implement features from TODO.md
- Optimize code performance
- Add unit tests
- Improve error handling
- Add new language support (create new JSON file in locales/)

- TODO.md의 기능 구현
- 코드 성능 최적화
- 단위 테스트 추가
- 오류 처리 개선
- 새로운 언어 지원 추가 (locales/에 새 JSON 파일 생성)

### Questions? / 질문이 있으신가요?

Feel free to open an issue for any questions or discussions!

질문이나 토론이 있으시면 이슈를 열어주세요!

---

## 한국어

### 기여 방법

StayAwake에 기여하는 방법은 여러 가지가 있습니다:

1. **버그 신고**: 버그를 발견하셨나요? 이슈를 열어주세요!
2. **기능 제안**: 아이디어가 있으신가요? 이슈에서 공유해주세요!
3. **코드 제출**: 버그 수정이나 기능 추가를 Pull Request로 제출
4. **문서 개선**: README, 주석 등을 개선하는 데 도움
5. **번역**: 애플리케이션을 더 많은 언어로 번역하는 데 도움

### 개발 환경 설정

1. **저장소 포크**
   ```bash
   git clone https://github.com/yourusername/stayAwake.git
   cd stayAwake
   ```

2. **의존성 설치**
   ```bash
   pip install -r requirements.txt
   ```

3. **번역 파일 동기화** (실행 전 필수)
   ```bash
   py scripts/sync_locales.py
   ```
   이것은 `locales/`의 JSON 파일에서 `src/_languages.py`를 생성합니다.

4. **애플리케이션 실행**
   ```bash
   py src/main.py
   ```

4. **변경사항 만들기**

5. **변경사항 테스트**
   - Windows 10/11에서 테스트
   - 모든 기능이 작동하는지 확인
   - 오류 확인

6. **Pull Request 제출**
   - 새 브랜치 생성: `git checkout -b feature/your-feature-name`
   - 변경사항 커밋: `git commit -m "Add your feature"`
   - 포크에 푸시: `git push origin feature/your-feature-name`
   - GitHub에서 Pull Request 열기

### 코드 스타일

- PEP 8 Python 스타일 가이드 준수
- 의미 있는 변수 및 함수 이름 사용
- 복잡한 로직에 주석 추가
- 함수를 집중적이고 작게 유지
- print 문 대신 logging 사용
- 예외를 구체적으로 처리 (bare `except:` 피하기)

### 커밋 메시지

명확하고 설명적인 커밋 메시지를 작성하세요:

**좋은 예:**
```
다크 모드 지원 추가
타이머 만료 알림 수정
설정 로딩의 오류 처리 개선
```

**나쁜 예:**
```
수정
업데이트
변경사항
```

### Pull Request 가이드라인

- **PR은 집중적으로**: PR당 하나의 기능이나 버그 수정
- **변경사항 설명**: 무엇을 왜 변경했는지 설명
- **충분히 테스트**: 모든 것이 작동하는지 확인
- **문서 업데이트**: 필요시 README 업데이트
- **체크리스트 따르기**: PR 설명의 항목 확인

### 기여할 수 있는 것들

#### 초보자를 위한 것들

- 문서의 오타 수정
- 코드 주석 개선
- 더 많은 예제 추가
- 다양한 시스템에서 테스트
- 버그 신고

#### 경험 많은 개발자를 위한 것들

- TODO.md의 기능 구현
- 코드 성능 최적화
- 단위 테스트 추가
- 오류 처리 개선
- 새로운 언어 지원 추가

### 질문이 있으신가요?

질문이나 토론이 있으시면 이슈를 열어주세요!

---

## Code of Conduct / 행동 강령

Be respectful and constructive in all interactions.

모든 상호작용에서 존중하고 건설적으로 행동하세요.

