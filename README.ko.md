<p align="center">
  <img src="assets/lumosylva-skills-logo.svg" alt="Lumosylva Skills 로고" width="112" height="112">
</p>

<h1 align="center">Lumosylva Skills</h1>

<p align="center">
  <a href="https://github.com/Lumosylva/lumosylva-skills/releases/latest"><img src="https://img.shields.io/github/v/release/Lumosylva/lumosylva-skills" alt="최신 릴리스"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Lumosylva/lumosylva-skills" alt="라이선스"></a>
  <a href="https://www.skills.sh/lumosylva/lumosylva-skills"><img src="https://img.shields.io/badge/skills.sh-Compatible-2ea44f" alt="skills.sh 호환"></a>
</p>

<p align="center"><a href="README.md">English</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a></p>

구조적인 소프트웨어 개발 워크플로를 위한 Agent Skills 모음입니다. `skills` CLI로 설치할 수 있습니다.

## 설계 원칙

Lumosylva Skills는 조사, 아이디어 탐색, 계획, 구현, 검토를 별도의 모드로 나누고 각 모드의 역할과 권한 범위를 정의합니다. 스킬을 설치해도 모드가 자동으로 활성화되거나 Agent의 기존 지침과 권한을 덮어쓰지 않습니다.

## 스킬 목록

이 저장소는 `skills/<skill-name>/SKILL.md` 구조를 사용합니다.

| 스킬 | 용도 |
|------|------|
| [general-spec](skills/general-spec/SKILL.md) | 선택형 워크플로 안내 및 작업 기록 템플릿 |
| [project-research](skills/project-research/SKILL.md) | 코드베이스 조사 |
| [project-innovate](skills/project-innovate/SKILL.md) | 여러 접근 방식 탐색 |
| [project-plan](skills/project-plan/SKILL.md) | 구현 계획 작성 |
| [project-execute](skills/project-execute/SKILL.md) | 승인된 계획 실행 |
| [project-review](skills/project-review/SKILL.md) | 구현 결과 검토 |

각 모드 스킬은 독립적으로 사용할 수 있습니다. 워크플로 개요와 선택형 작업 기록 템플릿이 필요하면 `general-spec`도 설치하세요.

## 워크플로 개요

```
조사 -> 아이디어 탐색 -> 계획 -> 실행 -> 검토
                           ^       |
                           +-- 문제 발견 (project-plan 요청)
```

필요한 단계의 스킬을 명시적으로 호출하세요. 새 대화에서 모드가 자동 활성화되지 않으며, 작업 완료나 실패로 모드가 자동 전환되지 않습니다.

## 다섯 가지 협업 모드

| 모드 | 스킬 | 목표 | 주요 작업 |
|------|------|------|----------|
| 조사 | `project-research` | 요구사항과 코드베이스 파악 | 파일을 읽고 제약을 보고하며 기본적으로 작업 트리를 변경하지 않음 |
| 아이디어 탐색 | `project-innovate` | 접근 방식 비교 | 구현 없이 선택지와 장단점 검토 |
| 계획 | `project-plan` | 구현 계획 수립 | 계획 제시, 코드 변경 없음 |
| 실행 | `project-execute` | 승인된 계획 구현 | 승인 범위 내에서 변경하고 결과 검증 |
| 검토 | `project-review` | 구현 평가 | 편차와 위험 보고, 기본적으로 수정이나 커밋은 하지 않음 |

## 사용 예시

구현 전에 최종 계획을 제시합니다. 사용자가 `project-execute`를 명시적으로 호출하면 기본적으로 해당 계획을 승인한 것으로 간주합니다. 단, 사용자가 거부하거나 수정을 요청한 경우는 예외입니다. 이후 합의된 범위에서 실행하고 검증 결과를 보고합니다.

<p align="center">
  <img src="assets/project-plan.png" alt="사용자 승인을 기다리는 프로젝트 계획" width="900">
</p>
<p align="center"><em>작업을 계획하고 구현 범위를 확인합니다.</em></p>

<p align="center">
  <img src="assets/project-execute.png" alt="프로젝트 실행 및 검증 결과 요약" width="900">
</p>
<p align="center"><em>승인된 계획을 실행하고 완료 내용과 테스트 결과를 보고합니다.</em></p>

한 단계를 확인한 뒤 `YOLO_MODE=On`을 설정하면 승인된 계획의 남은 단계를 중간 확인 없이 계속 진행합니다. 각 단계의 검증과 결과 기록은 계속 수행합니다.

<p align="center">
  <img src="assets/yolo-mode-on.png" alt="실행 중 YOLO_MODE=On을 설정하는 예시" width="900">
</p>
<p align="center"><em>YOLO_MODE=On으로 승인된 체크리스트를 중간에 멈추지 않고 진행합니다.</em></p>

## 설치

```bash
npx skills add Lumosylva/lumosylva-skills
```

CLI가 Agent를 감지하거나 설치 대상을 선택하라고 안내할 수 있습니다. 필요한 스킬을 선택하세요. 각 모드는 독립적으로 사용할 수 있습니다. 설치하지 않고 목록만 보려면:

```bash
npx skills add Lumosylva/lumosylva-skills --list
```

## 모드 사용

Agent의 스킬 인터페이스에서 스킬을 명시적으로 요청하거나 “project-research로 이 문제를 조사해 줘”와 같이 요청하세요. `/project-research` 같은 단축 명령 지원 여부는 클라이언트에 따라 다릅니다. 계획에 단순히 “네”라고 답해도 `project-execute`가 활성화되지는 않습니다. 실행할 준비가 되면 해당 스킬을 명시적으로 호출하세요. 최종 계획이 제시된 경우 명시적인 Execute 호출은 기본적으로 계획 승인을 의미합니다(거부 또는 수정 요청이 없는 경우).

모드가 활성화된 동안 응답은 `[MODE: RESEARCH]`, `[MODE: INNOVATE]`, `[MODE: PLAN]`, `[MODE: EXECUTE]`, `[MODE: REVIEW]` 중 하나로 시작하고 이후에는 사용자의 언어로 이어집니다. 조사, 아이디어 탐색, 계획, 검토는 기본적으로 읽기 전용입니다. 브랜치 생성, 커밋, 푸시에는 별도의 명시적 승인이 필요합니다. Execute에는 제시된 최종 계획과 명시적인 `project-execute` 호출이 필요합니다. 호출은 기본적으로 계획을 승인하고 계획 및 실행 진행 상황을 `.tasks/`에 기록하는 것을 허용합니다. 승인 범위를 벗어나는 변경에는 수정된 계획이 필요합니다.

선택형 `general-spec` 스킬은 워크플로 개요와 재사용 가능한 작업 기록 템플릿을 제공합니다. 설치해도 다른 모드 스킬이 자동으로 로드되거나 활성화되지는 않습니다.

### Execute 작업 기록

작업 기록 위치는 사용자가 지정한 프로젝트 경로, 현재 디렉터리가 속한 Git worktree 루트, 클라이언트가 제공한 단일 프로젝트/워크스페이스 루트, 현재 작업 디렉터리 순으로 선택합니다. 클라이언트 루트가 여러 개이고 판단이 모호하면 사용자에게 확인합니다. `.tasks/`가 없으면 만들고 계획, 체크리스트, 해당 인터페이스 및 데이터 규칙, 검증 항목과 진행 상황을 `YYYY-MM-DD_plan-xxx.md` 파일에 저장합니다. 파일은 독점적이고 덮어쓰지 않는 방식으로 만들며 이름이 충돌하면 다른 접미사로 다시 시도합니다. 안전한 독점 생성을 지원하지 않으면 중단하고, 작업 파일에 기록했다고 주장하지 않고 응답에서 차단 사유를 알립니다.

### 단계별 확인

`YOLO_MODE`는 승인된 Execute 계획에서 확인 방식을 제어합니다. 이는 한 번의 `project-execute` 호출에 대한 대화 설정이며 운영체제 환경 변수나 영구 설정이 아닙니다. 호출 시 `YOLO_MODE=Ask` 또는 `YOLO_MODE=On`을 지정할 수 있으며, 생략하면 기본값은 `Off`입니다.

- **Off**(기본값): 체크리스트의 각 최상위 항목을 시작하기 전에 확인하고 승인을 기다립니다. 한 번의 승인은 해당 항목에 기술된 관련 변경을 포함합니다.
- **Ask**: 독립적으로 검토할 수 있는 변경 그룹마다 확인합니다. 하나의 그룹은 계획된 결과물을 제공하고 검증하는 데 필요한 구현, 직접 관련된 테스트와 문서 변경을 포함합니다. 각 부분이 독립적인 수용 기준을 가지며 별도로 제공하거나 되돌릴 수 있을 때만 나눕니다. 파일, 코드 줄, 도구 호출 단위로 나누지 않습니다. 계획에서 승인된 읽기 전용 조사와 검증에는 추가 확인이 필요하지 않습니다.
- **On**: 승인된 계획 범위 내에서 중간 확인 없이 계속 실행합니다.

이는 모델을 위한 워크플로 지침이며 강제 실행 장치는 아닙니다. 승인 범위를 넓히거나 클라이언트/도구 권한 또는 별도 승인을 우회하지 않습니다.

## 기여

이슈와 Pull Request를 환영합니다.

## 라이선스

MIT License. 자세한 내용은 [LICENSE](LICENSE)를 참고하세요.
