# 빌드 정보 — BOOST (pomodoro) 0.1.11

## 산출물 (사실)

- `pomodoro/dist/com.hun4175.pomodoro.debug.0.1.11.rpk`
- 크기: 941545 bytes
- SHA256: `d53c600d6cff1232f91a5e5402496a6ba96f17e79c3299e3d2689f9318f7dc78`
- package `com.hun4175.pomodoro`(변경 없음) · 앱 이름 `BOOST` · versionName 0.1.11 / versionCode 12
- 빌드: aiot-toolkit 2.0.5 (`npm run build`, `build success` 로그 확인). 박스 교체로 `node_modules`가 사라져 `npm ci`(package-lock 그대로)로 다시 설치한 뒤 빌드함
- 서명: aiot-toolkit 2.0.5 내장 디버그 인증서 (toolkit 기본 `pem/private.pem`, `pem/certificate.pem`). 별도 서명 키는 쓰지 않음
- rpk 안 `manifest.json`·`manifest-watch.json`: name `BOOST`, 0.1.11/12, icon `/common/logo.png`
- rpk 안 `common/logo.png` SHA256 `f8cd4b1e357cddc7f1255886e279d1479a93e44f96e42dd314a571a77953eb37` = `src/common/logo.png` = `docs/icon-design/sweep-clock/icon-192.png`(192×192 RGBA 8bit, 16989 bytes). 바이트 동일 확인
- rpk 안 파일 73개. `common/booster/*.png` 60장, `common/ui/*.png` 5장이 `src/`의 원본과 바이트 동일(0.1.10과 같은 리소스). 글꼴 파일은 들어 있지 않음
- 단위 테스트: 89 passed, 0 failed (`timer.test.mjs`, `project.test.mjs`, `page-sim.test.mjs`)
- 실기기 설치: 하지 않음

## 변경

- 앱 아이콘만 교체: A SECTOR(네온 부채꼴, 26554 bytes) → SWEEP CLOCK(흰 베젤 시계판, 남은 집중 빨강·휴식 초록 조각, 16989 bytes). manifest `icon` 경로 `/common/logo.png`는 그대로
- `logo.png`는 manifest `icon`에서만 쓴다(스플래시·페이지 안 사용 없음)
- 화면·조작·타이머·저장(0.1.10 테마 순서, 백그라운드 일시정지 보존)은 0.1.10과 같음

## 이전 산출물

- `pomodoro/dist/com.hun4175.pomodoro.debug.0.1.10.rpk` (이 버전 산출물에서는 제거)
- 크기: 951398 bytes
- SHA256: `71e3212b1b71b6d46954ac3a9e6ed2f8933ac13f14e8e97b7322bf5a23f92527`
- versionName 0.1.10 / versionCode 11
