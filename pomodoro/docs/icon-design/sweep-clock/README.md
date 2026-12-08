# BOOST 앱 아이콘 — SWEEP CLOCK (0.1.11 확정)

흰 베젤 시계판. 바늘이 12시에서 시계 방향으로 지나간 곳은 검정, 남은 집중 시간은 빨강(#FF4B4B), 12시 직전은 초록(#3DDC84) 휴식 조각이다. 기본 테마 SWEEP과 같은 모양이다. 글자, 외부 이미지, 웹폰트는 쓰지 않았다.

- `icon-192.png`: 192×192 RGBA, 불투명 검정 바탕. `scripts/gen-preview.py`가 바이트 그대로 `src/common/logo.png`(manifest `icon`)로 복사한다.
- `icon-512.png`: 마스터.
- 핵심 도형은 내접원 반지름의 약 88% 안에 있어 원형 마스크에도 잘리지 않는다.
- `gen_icons.py`: Web Designer의 2차 시안 생성기(Pillow, 결정적)를 그대로 둔 것이다. 이 아이콘과 함께 다른 시안 두 개와 비교 이미지도 만들고, 비교용으로 이전 아이콘 `current-logo.png`(= `../A/icon-192.png`)를 읽는다. 레포에는 확정한 SWEEP CLOCK만 올렸다.

이전 아이콘(0.1.8~0.1.10)은 `../A/`(A SECTOR)에 있다.
