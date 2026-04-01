# My Project

아이디/비밀번호 기반의 로그인 및 회원가입 기능을 제공하는 CLI 프로그램

## 프로젝트 구조
```
my-project/
├── src/
│   ├── main.py    # 메인 실행 파일 (로그인 로직 포함)
│   └── sub.py     # 회원가입 파일
└── docs/
    └── README.md
```

## 실행 방법

python src/main.py

## 기능

- 회원가입: 아이디 중복 확인, 비밀번호 일치 검증
- 로그인: 아이디/비밀번호 일치 확인

## 사용 예시

=== 메인 메뉴 ===
1. 로그인
2. 회원가입
3. 종료
선택 (1-3): 2

=== 회원가입 ===
사용할 아이디: june
사용할 비밀번호: 1234
비밀번호 확인: 1234
회원가입이 완료되었습니다. 아이디: june

## Git 브랜치 전략

| 브랜치 | 설명 |
|--------|------|
| main | 최종 병합 브랜치 |
| feature/login | 로그인 기능 추가 (FF merge) |
| feature/signup | 회원가입 기능 추가 (3-way merge) |
| feature/conflict-test | 출력 메시지 수정 (conflict 해결) |