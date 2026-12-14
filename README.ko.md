<h1 align="center">Conto</h1>

<p align="center"><b>영수증을 내미는 AI 에이전트.</b></p>

<p align="center">
컨트롤타워 하나와 팀 셋으로 된 Claude Code 템플릿입니다.<br>
팀은 「다 했다」고 말하는 것으로 끝낼 수 없습니다. 파일 경로와 증거를 내야 하고,<br>
컨트롤타워가 그것을 확인한 뒤에야 답이 사용자에게 갑니다.
</p>

<p align="center">
컨트롤타워 <b>1</b> · 팀 <b>3</b> · 규칙 <b>7</b> · 보고 검사 훅 <b>1</b>
</p>

<p align="center"><a href="README.md">English</a></p>

<p align="center">
  <img src="assets/demo.gif" alt="Conto 데모: 한 줄 요청, researcher에게 가는 지시서 표, artifacts와 evidence가 담긴 결과 계약, 각 계약을 통과시킨 보고 검사 훅, writer에게 가는 지시서 표, 컨트롤타워의 검증 표, 최종 문서" width="900">
</p>
<p align="center"><sub>실제 실행 기록을 줄이고 빠르게 재생한 것입니다(로컬 경로는 짧게 줄임). 그 실행의 실제 산출물은 <a href="examples/">examples/</a>에 있습니다.</sub></p>

## 빠른 시작

[Claude Code](https://docs.claude.com/en/docs/claude-code/overview)와 Python 3(훅용)이 필요합니다. 훅은 `python3`을 먼저 찾고 없으면 `python`을 쓰므로, Windows에서 `python`만 되는 환경도 괜찮습니다.

```bash
git clone https://github.com/SaintEvilKim/conto.git my-project
cd my-project
claude
```

이 세 명령은 Windows PowerShell과 Git Bash에서도 그대로 됩니다. 내 깃허브에 사본을 두려면 저장소 페이지에서 **Use this template**을 눌러 저장소를 만든 뒤, 그 저장소를 같은 방식으로 clone합니다(`git clone https://github.com/<you>/<your-repo>.git my-project`).

먼저 규칙이 실렸는지 확인합니다. `Which CLAUDE.md files did you load?`라고 물어, 답에 이 프로젝트의 `CLAUDE.md`(첫 제목 "Conto: the control tower")가 있어야 합니다. 없으면 종료하고 프로젝트 폴더 안에서 `claude`를 다시 시작합니다.

그다음 두 종류 이상의 일이 필요한 요청을 보냅니다. 예:

```text
Compare 3 open-source note-taking apps for a small team: researcher collects the facts with sources, then writer turns them into a one-page brief at output/brief.md.
```

## 동작 방식

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
  <img src="assets/architecture-light.svg" alt="사용자가 컨트롤타워 Conto에 요청 하나를 보내면 Conto가 researcher, writer, builder에게 지시서를 보낸다. 각 팀은 결과 계약을 돌려주고 보고 검사 훅이 이를 점검하며, Conto는 영수증을 확인한 뒤 답한다." width="900">
</picture>

1. **분석.** Conto가 목표, 산출물, 완료를 어떻게 확인할지를 다시 정리합니다.
2. **배정.** 모든 인계는 느슨한 프롬프트가 아니라 지시서([`templates/brief.md`](templates/brief.md))로 합니다.
3. **검증.** 각 팀은 JSON 결과 계약으로 끝냅니다. 훅이 형식과 경로를 점검하고, 나머지는 Conto가 확인해 검증 표로 보여 줍니다.
4. **한 번에 보고.** 무엇을 냈는지, 어디 있는지, 어떻게 확인했는지, 무엇이 아직 미확인인지를 답 하나로 받습니다.

```text
.
├── CLAUDE.md                  # Conto: 작업 순서와 7개 규칙
├── .claude/
│   ├── agents/
│   │   ├── researcher.md      # 출처가 붙은 사실
│   │   ├── writer.md          # 문서와 글
│   │   └── builder.md         # 코드와 자동화
│   ├── hooks/check_report.py  # 보고 검사 훅(표준 라이브러리만 사용)
│   └── settings.json          # 훅을 SubagentStop에 연결
├── templates/brief.md         # 인계 양식
├── docs/                      # how-it-works.md, add-a-team.md
├── examples/                  # 녹화한 데모 실행의 산출물
└── tests/                     # 훅 단위 시험
```

자세한 내용: [`docs/how-it-works.md`](docs/how-it-works.md)

## 유튜브 튜토리얼 구성과 무엇이 다른가요?

우리가 확인한 튜토리얼·글 8건은 대부분 서브에이전트를 *만드는* 법(역할, 프롬프트, 도구 선택)을 다룹니다. 그 부분은 쉬운 부분이고 Conto도 합니다. 그 8건에서 대체로 다루지 않은 것은 일이 어떻게 돌아오고 어떻게 확인되는가입니다. Conto는 다음 운영 규칙을 한 템플릿에 고정했습니다.

| 규칙 | 뜻 | 위치 |
|---|---|---|
| 결과 계약 | 모든 팀은 `status`, `artifacts`, `evidence`, `unverified`로 끝냅니다. | [`CLAUDE.md`](CLAUDE.md) 규칙 2, 각 [에이전트 파일](.claude/agents/researcher.md) |
| 컨트롤타워 검증 | 산출물 경로가 실제로 있어야 하고, `pass`에는 증거가 필요하며, 사용자는 검증 표를 받습니다. | [`CLAUDE.md`](CLAUDE.md) 규칙 3 |
| 막히면 담당자와 함께 올림 | 막힌 팀은 추측으로 메우지 않고 `blocked`와 빠진 것의 담당자를 돌려줍니다. | [`CLAUDE.md`](CLAUDE.md) 규칙 4, 에이전트 공통 규칙 5 |
| 사용자 문장 잠금 | 사용자가 쓴 문장은 한 글자도 바꾸지 않고, 고칠 점은 제안만 합니다. | [`CLAUDE.md`](CLAUDE.md) 규칙 5, [`templates/brief.md`](templates/brief.md) |
| 긴 작업 중간저장 | 여러 단계 작업은 진행 파일을 쓰고, 한도에 걸리면 먼저 저장한 뒤 반환합니다. | [`CLAUDE.md`](CLAUDE.md) 규칙 6, 에이전트 공통 규칙 4 |
| 보고 검사 훅 | `SubagentStop` 훅이 결과 계약을 점검하고, 잘못된 보고는 한 번 돌려보냅니다. | [`.claude/hooks/check_report.py`](.claude/hooks/check_report.py), [`.claude/settings.json`](.claude/settings.json) |
| 팀끼리 직접 호출 금지 | 규칙으로 명시합니다. 위임은 컨트롤타워만 합니다. | [`CLAUDE.md`](CLAUDE.md) 규칙 7, 에이전트 공통 규칙 6 |

우리가 확인한 튜토리얼·글 8건에서는 사용자 문장 잠금, 보고 형식을 점검하는 훅, 중간저장을 규칙으로 정한 것을 찾지 못했고, 검증 계약과 `blocked` 상향은 더 느슨한 형태로만 보였습니다. 이 생각들 하나하나가 새로운 것은 아니며, 여러 개를 함께 갖춘 템플릿도 있습니다(예: [claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow)). Conto의 요점은 이 조합을 10분이면 읽을 수 있는 작은 템플릿 하나에 고정했다는 데 있습니다.

## 팀 추가

에이전트 파일 하나를 복사하고 `CLAUDE.md`의 팀 표에 한 줄을 더합니다. 훅은 `.claude/agents/`에 파일이 있는 에이전트를 모두 점검하므로 새 팀도 첫 실행부터 검사를 받습니다. 순서: [`docs/add-a-team.md`](docs/add-a-team.md)

## 한계

- **토큰을 더 씁니다.** 인계마다 별도 문맥을 가진 서브에이전트가 돌고, 검증도 추가 작업입니다. 데모 실행(팀 둘, 웹 조회 33회)에는 API 사용료로 약 1.07달러가 들었습니다.
- **Claude Code가 필요합니다.** 에이전트, 훅 연결, `CLAUDE.md`는 Claude Code의 규약입니다.
- **훅은 형식을 보지 품질을 보지 않습니다.** 파일이 있는지는 알지만 그 파일이 좋은지는 모릅니다. 그것은 여전히 컨트롤타워와 사용자의 몫입니다.
- **`CLAUDE.md`가 실려야 규칙이 작동합니다.** 프로젝트 폴더에서 Claude Code를 시작하고, 어떤 `CLAUDE.md`를 읽었는지 물어 확인하십시오. 다른 위치에서 돌린 초기 데모 실행은 이 파일을 싣지 못했고, 그 답변에는 지시서 표도 검증 표도 없었습니다.
- **규칙은 지시이지 보장이 아닙니다.** 컨트롤타워도 `CLAUDE.md`를 따르는 모델이라 팀이나 단계를 건너뛸 수 있습니다. 훅은 팀 보고를 점검하고, 검증 표는 사용자가 컨트롤타워를 점검하는 자리입니다.
- **한 사람이 쓰던 구조에서 출발했습니다.** 1인 사무실에서 매일 쓰던 구조를 일반화한 것입니다. 각자의 일에 맞게 규칙을 고쳐 쓰십시오.

## 훅 시험 실행

```bash
python3 -m unittest discover -s tests -v   # macOS, Linux
python -m unittest discover -s tests -v    # Windows (PowerShell or Git Bash)
```

Windows에서는 `python3`이 Microsoft Store 바로가기일 뿐이라 실패하는 경우가 많으니 `python`을 씁니다. 실행 결과가 `OK`로 끝나면 됩니다.

## 라이선스

[MIT](LICENSE)
