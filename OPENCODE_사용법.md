# OpenCode에서 보고서 다시 만들기

저장소를 OpenCode로 연다. 프로젝트 스킬은 `.opencode/skills/pesticide-mixture-report/SKILL.md`에 있다. 이 지침은 영어 제목과 본문, 간결한 문장, 표와 그림 중심 구성, PDF 글자 깨짐 점검, 근거 해석 기준, 최종 검토 절차를 모두 포함한다.

OpenCode 채팅창에는 아래 한 줄만 입력하면 된다.

> Use the `pesticide-mixture-report` skill. Review the repository evidence, update `report/generate_report.py` as needed, regenerate `report/pesticide_mixture_network_report.pdf`, and complete every final check in the skill.

생성된 PDF에서 한글 파일명, 네모 글리프, 제목 계층, 표와 그림의 잘림이 없는지 확인한다. 문제가 있으면 PDF를 직접 편집하지 않고 생성 스크립트를 수정한 뒤 다시 만든다.
