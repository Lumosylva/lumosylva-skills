<p align="center">
  <img src="assets/lumosylva-skills-logo.svg" alt="Lumosylva Skills 標誌" width="112" height="112">
</p>

<h1 align="center">Lumosylva Skills</h1>

<p align="center">
  <a href="https://github.com/Lumosylva/lumosylva-skills/releases/latest"><img src="https://img.shields.io/github/v/release/Lumosylva/lumosylva-skills" alt="最新版本"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Lumosylva/lumosylva-skills" alt="授權條款"></a>
  <a href="https://www.skills.sh/lumosylva/lumosylva-skills"><img src="https://img.shields.io/badge/skills.sh-Compatible-2ea44f" alt="相容於 skills.sh"></a>
</p>

<p align="center"><a href="README.md">English</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a></p>

一組用於建構結構化軟體開發流程的 Agent Skills，可透過 `skills` CLI 安裝。

## 設計理念

Lumosylva Skills 將調研、方案探索、規劃、執行與審查分為不同模式，並為每種模式定義職責與授權範圍。安裝技能不會自動啟用模式，也不會覆蓋 Agent 既有的指示與權限。

## 技能列表

本儲存庫採用 `skills/<skill-name>/SKILL.md` 結構：

| 技能 | 用途 |
|------|------|
| [general-spec](skills/general-spec/SKILL.md) | 選用的流程參考與任務檔範本 |
| [project-research](skills/project-research/SKILL.md) | 調研程式碼庫 |
| [project-innovate](skills/project-innovate/SKILL.md) | 探索不同方案 |
| [project-plan](skills/project-plan/SKILL.md) | 制定實作計畫 |
| [project-execute](skills/project-execute/SKILL.md) | 執行已核准的計畫 |
| [project-review](skills/project-review/SKILL.md) | 審查實作結果 |

每種模式技能皆可獨立使用。如需流程概覽與選用的任務檔範本，也可安裝 `general-spec`。

## 工作流程概覽

```
調研 -> 構思 -> 規劃 -> 執行 -> 審查
                         ^        |
                         +-- 發現問題（重新請求 project-plan）
```

請明確呼叫所需階段的技能。新工作階段不會自動啟用任何模式；任務完成或失敗也不會自動切換模式。

## 五種協作模式

| 模式 | 技能 | 目標 | 主要工作 |
|------|------|------|----------|
| 調研 | `project-research` | 了解需求與程式碼庫 | 閱讀檔案並回報限制；預設不修改工作目錄 |
| 構思 | `project-innovate` | 比較不同方案 | 探討選項與取捨，不進行實作 |
| 規劃 | `project-plan` | 制定實作計畫 | 提出清單；不修改程式碼 |
| 執行 | `project-execute` | 實作已核准計畫 | 依核准範圍修改並驗證結果 |
| 審查 | `project-review` | 評估實作結果 | 回報偏差與風險；預設不修復或提交 |

## 使用範例

實作前先呈現最終計畫。使用者明確呼叫 `project-execute` 時，預設視為核准該計畫，除非使用者拒絕或要求修改；接著依約定範圍執行並回報驗證結果。

<p align="center">
  <img src="assets/project-plan.png" alt="等待使用者核准的專案計畫" width="900">
</p>
<p align="center"><em>先規劃工作並確認實作範圍。</em></p>

<p align="center">
  <img src="assets/project-execute.png" alt="專案執行與驗證結果摘要" width="900">
</p>
<p align="center"><em>執行已核准計畫，並回報完成內容與測試結果。</em></p>

確認某個步驟後，可設定 `YOLO_MODE=On`，讓 Execute 連續完成已核准計畫中的其餘步驟，不再逐步暫停確認。Execute 仍會驗證每個步驟並記錄結果。

<p align="center">
  <img src="assets/yolo-mode-on.png" alt="專案執行時設定 YOLO_MODE=On 的範例" width="900">
</p>
<p align="center"><em>使用 YOLO_MODE=On 連續執行已核准清單，不必在步驟間暫停。</em></p>

## 安裝

```bash
npx skills add Lumosylva/lumosylva-skills
```

CLI 可能會自動偵測 Agent，也可能提示選擇目標。選擇需要的技能即可；每種模式都能獨立使用。若只想列出技能而不安裝：

```bash
npx skills add Lumosylva/lumosylva-skills --list
```

## 使用各種模式

請透過 Agent 的技能介面明確指定技能，例如「使用 project-research 調查這個問題」。部分 Agent 提供 `/project-research` 等快捷指令，視用戶端而定。單獨回答「同意」不會啟用 `project-execute`；準備執行時仍須明確呼叫該技能。若已呈現最終計畫，明確呼叫 Execute 預設即核准該計畫，除非使用者拒絕或要求修改。

模式啟用期間，回覆會以 `[MODE: RESEARCH]`、`[MODE: INNOVATE]`、`[MODE: PLAN]`、`[MODE: EXECUTE]` 或 `[MODE: REVIEW]` 開頭，其餘內容使用者的語言。調研、構思、規劃與審查預設為唯讀。建立分支、提交與推送需另行授權。Execute 必須有已呈現的最終計畫及明確的 `project-execute` 呼叫；該呼叫預設核准計畫，並授權將計畫與執行進度記錄在 `.tasks/`。超出核准範圍的變更需重新制定計畫。

選用的 `general-spec` 技能提供流程概覽與可重複使用的任務記錄範本。安裝 `general-spec` 不會自動載入或啟用其他模式技能。

### Execute 任務記錄

Execute 依序選擇任務記錄目錄：使用者明確指定的專案路徑、目前目錄所屬的 Git worktree 根目錄、用戶端提供的唯一專案／工作區根目錄，最後是目前工作目錄。若多個用戶端根目錄仍有歧義，會詢問使用者。若 `.tasks/` 不存在則自動建立，並將計畫、清單、適用的介面與資料慣例、驗證項目及進度寫入 `YYYY-MM-DD_plan-xxx.md`。檔案採獨占且不覆寫的方式建立；若名稱衝突則更換後綴重試。若工具不支援安全的獨占建立，Execute 會停止並在回覆中說明阻塞，不會聲稱已寫入任務檔。

### 步驟確認

`YOLO_MODE` 僅控制已核准執行計畫中的確認方式。它是單次 `project-execute` 呼叫的對話設定，不是作業系統環境變數，也不會持續套用。呼叫 Execute 時可指定 `YOLO_MODE=Ask` 或 `YOLO_MODE=On`；若未指定，預設為 `Off`。

- **Off**（預設）：每個頂層清單項目開始前都會詢問並等待核准；一次核准涵蓋該項已列出的相關變更。
- **Ask**：每個可獨立審查的變更群組開始前都會詢問並等待核准。群組涵蓋交付並驗證同一計畫成果所需的全部變更，包括跨檔案的實作、直接相關測試與文件。只有在各部分有獨立驗收標準，且可分別交付或還原時才拆分；不依檔案、程式碼行或工具呼叫拆分。計畫已授權的唯讀檢查與驗證不需額外確認。
- **On**：在已核准計畫範圍內連續執行，不需中途確認。

以上是提供模型參考的流程指示，並非強制執行機制；不會擴大核准範圍，也不會繞過用戶端或工具權限及其他授權要求。

## 貢獻

歡迎提交 Issue 與 Pull Request。

## 授權條款

MIT License，詳見 [LICENSE](LICENSE)。
