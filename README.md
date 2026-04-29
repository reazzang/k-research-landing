# K-Research 랜딩 페이지 + 활용사례 등록 자료

> data.go.kr 운영계정 신청 시 첨부할 **서비스 URL · 캡처화면 · 썸네일 · 로고**.

---

## 폴더 구조

```
landing/
├── README.md                    # 이 파일
├── index.html                   # 1장 짜리 서비스 소개 (배포용)
├── convert_to_png.py            # SVG → PNG 일괄 변환 (Chrome headless)
└── assets/
    ├── logo.svg / logo.png              # 640×240 (포트폴리오용)
    ├── thumbnail.svg / thumbnail.png    # 248×93 (대표 이미지/썸네일)
    └── mockups/
        ├── 01_dashboard.{svg,png}       # 메인 대시보드
        ├── 02_detail.{svg,png}          # 공고 상세 (자격 매칭)
        ├── 03_order_plan.{svg,png}      # 발주계획 분기 타임라인
        ├── 04_profile.{svg,png}         # 자격 등록
        └── 05_alert.{svg,png}           # 알림 설정
```

---

## A. 활용사례 등록 폼 — 파일 매핑

data.go.kr 활용사례 등록 화면에 다음과 같이 첨부:

| 폼 항목 | 첨부 파일 | 비고 |
|---|---|---|
| **기능 및 서비스 화면** (5장) | `mockups/01_dashboard.png`<br>`mockups/02_detail.png`<br>`mockups/03_order_plan.png`<br>`mockups/04_profile.png`<br>`mockups/05_alert.png` | 5장 일괄 업로드 (각 100KB 이하, 30MB 한도 충분) |
| **대표 이미지(썸네일)** | `assets/thumbnail.png` | 248×93 권장 사이즈 정확 일치 |
| 공유 데이터 (선택) | – | 비워둬도 OK |
| 서비스 URL | (아래 §B 참고) | GitHub Pages 배포 후 URL |

---

## B. GitHub Pages 배포 (5분)

### 1. GitHub에 저장소 생성
```
https://github.com/new
- Repository name: k-research-landing
- Public 체크
- Add README.md 안 함 (이미 있음)
```

### 2. 로컬에서 푸시
```bash
cd /f/Claude_Code/K_Research/landing
git init
git add .
git commit -m "K-Research 랜딩 페이지"
git branch -M main
git remote add origin https://github.com/<본인아이디>/k-research-landing.git
git push -u origin main
```

### 3. GitHub Pages 활성화
저장소 → **Settings → Pages**:
- Source: `Deploy from a branch`
- Branch: `main` / Folder: `/ (root)`
- Save

### 4. 배포 URL 확인
1~2분 후 다음 주소에서 페이지 확인:
```
https://<본인아이디>.github.io/k-research-landing/
```

이 URL을 활용사례 등록 폼의 **서비스 URL** 칸에 입력.

---

## C. 폼 입력값 빠른 참조

### 활용사례명 (50자 이내)
```
K-Research: 중소사업자 맞춤 공공입찰 모니터링 서비스
```

### 국내외 구분
- ☑ 국내

### 분류 체계
- 산업·고용 / 또는 행정·재정 (드롭다운에서 가까운 것)

### 개발 유형
- ☑ 웹사이트

### 서비스 URL
- 위 §B에서 받은 GitHub Pages URL

### 서비스 설명 (4000 bytes 이하)
[index.html](index.html) §해결하는 문제 / §활용 데이터 / §데이터 활용 원칙 부분을 참고해 1500~2000 bytes 정도로 입력 (이미 [/research/공공데이터_가이드/운영계정_신청가이드.md](../research/공공데이터_가이드/운영계정_신청가이드.md) 에 작성된 텍스트 그대로 사용 가능)

### 기능 및 서비스 화면
- 텍스트 부분: §운영계정_신청가이드.md 의 화면 5종 설명 그대로
- 첨부 파일: 위 §A 의 5장 PNG

### 대표 이미지(썸네일)
- `assets/thumbnail.png`

### 개발자 유형
- ☑ 중소기업 및 종사자 (이미 선택됨)

### 개발자 소재지
- 본인 실제 주소

### 서비스 개시일(론칭일)
- 2026-10-01 (이미 입력됨)

### 자동등록방지
- captcha 입력

---

## D. PNG 재생성

목업이나 로고를 수정한 후 재생성:
```bash
cd /f/Claude_Code/K_Research/landing
python convert_to_png.py
```

> Chrome 경로가 다른 환경이면 [convert_to_png.py](convert_to_png.py) 의 `CHROME` 변수 수정.

---

## E. 검토 통과 팁

| 검토 포인트 | 대응 |
|---|---|
| 서비스 URL 접속 시 페이지 정상 표시 | GitHub Pages 배포 후 다른 브라우저에서 한번 더 확인 |
| 캡처가 실제 서비스인지 의심 | "개발 중 화면 (베타 오픈 2026.10 예정)" 명시 |
| 활용 목적이 모호 | §C 서비스 설명에서 "공공데이터법 제3조" 근거 명시 |
| 개인정보 재식별 우려 | "분석·서비스 제공 목적, 원자료 재배포 없음" 강조 |

---

## F. 다음 단계 체크리스트

```
[ ] 1. GitHub 저장소 생성 + 푸시
[ ] 2. GitHub Pages 활성화 확인
[ ] 3. 배포 URL 다른 브라우저에서 정상 표시 확인
[ ] 4. data.go.kr → 활용사례 등록 폼 작성 (위 §C)
[ ] 5. 7개 API 각각 운영계정 트래픽 변경 신청
   ([../research/공공데이터_가이드/운영계정_신청가이드.md](../research/공공데이터_가이드/운영계정_신청가이드.md))
[ ] 6. 1~3일 후 검토 결과 메일 확인
```
