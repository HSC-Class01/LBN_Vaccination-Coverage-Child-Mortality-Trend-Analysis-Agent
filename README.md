# 대한민국 코로나19 전후 영유아 예방접종률 및 생존지표 분석 에이전트

## 프로젝트 목적
대한민국의 코로나19 이전·유행기·이후에 영유아 예방접종률, 영아 사망률 및 예방 가능한 감염병 부담이 어떻게 변화했는지 분석한다. 백신이 영유아 생존에 기여한 정도를 평가하는 것을 장기 목표로 한다.

## 비교 기간
- 코로나19 이전: 2017~2019년
- 코로나19 유행기: 2020~2022년
- 코로나19 이후: 2023년 이후

## 현재 저장된 데이터
- 6세 완전접종률: 2018~2024년
- 영아 사망률: 2017~2025년
- 영아 사망률에서 환산한 첫돌 생존확률 근사치
- 기간별 단순 평균 비교 및 해석은 `reports/preliminary_analysis.md` 참조

## 그래프

아래 그래프는 저장소의 `reports/figures/` 폴더에 SVG 원본으로 저장되어 있으며, 보고서와 README에서 바로 확인할 수 있다.

1. ![6세 완전접종률 추이](reports/figures/01_childhood_vaccination_coverage.svg)
2. ![영아 사망률 추이](reports/figures/02_infant_mortality.svg)
4. ![코로나19 전후 영아 사망률 평균](reports/figures/04_period_average_comparison.svg)
5. ![예방접종률과 영아 사망률 관계](reports/figures/05_vaccination_vs_infant_mortality.svg)

## 주요 파일
- `data/observed_global_regional_indicators.csv`: 대한민국 코로나19 전후 지표
- `reports/preliminary_analysis.md`: 분석 보고서
- `data_sources.md`: 출처 및 지표 정의

## 중요한 해석 원칙
예방접종률과 영아 사망률의 동시 변화만으로 백신의 인과효과를 주장하지 않는다. 백신으로 예방 가능한 질병별 연령별 사망자 수, 접종력, 인구분모 및 교란요인을 확보한 뒤 예방가능 사망을 추정해야 한다. 생존확률 환산치는 생명표 기반 정식 생존율이 아니다.

## 공식 자료
- 질병관리청 예방접종률: https://cert.kdca.go.kr/irhp/infm/goVcntInfo.do?menuCd=165&menuLv=1
- 국가데이터처 영아사망률: https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?freq=Y&idx_cd=H0033&period=N&stts_cd=H003301
- KICCE 2025 영유아 주요 통계: https://repo.kicce.re.kr/bitstream/2019.oak/6089/2/ES2601.pdf


## 그래프 해석 주의
예방접종률은 질병관리청 6세 코호트 완전접종률(2018~2025)이며, 2025년부터 발표자료의 연령별 통계가 갱신되어 6세 완전접종률 90.5%를 포함했다. 영아 사망률은 국가데이터처의 공식 통계이며 2025년 2.0‰까지 포함한다. 5세 미만 사망률은 UNICEF/UN IGME의 별도 추정 지표로 2024년까지 표시한다. 예방접종률-영아 사망률 산점도는 연도별 생태학적 비교로 인과관계를 증명하지 않는다.


## 분석 범위: 대한민국 한정
본 프로젝트는 대한민국에서 발표된 질병관리청, 국가데이터처(KOSIS), 국내 공공기관의 통계와 국내 연구자료만을 사용한다. WHO·UNICEF 등 해외 전체 또는 국가 간 비교 수치는 국내 분석 결과에 혼합하지 않는다. 5세 미만 사망률 등 국내에서 동일 기준의 연속 시계열을 확보하지 못한 지표는 검증 전까지 분석 그래프에서 제외한다.
