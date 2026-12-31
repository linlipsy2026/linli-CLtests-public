# linli-CLtests · 諮商心理師國考題庫

**林俐 諮商心理師製作** · 公開測試版 `v0.1.0-beta.4` · [更新紀錄](CHANGELOG.md)

用 Codex 練習民國 108–114 年的諮商心理師國考。六科共 9 屆，收錄 2,160 題選擇題、113 道申論大題。個人計分板會記住各科表現、收藏和錯題，讓你下次從上次停下的地方繼續。

想直接用瀏覽器複習？[開啟林俐的國考網站](https://linliforcounselingexamination.netlify.app/)。網站與本機 Skill 各自保存進度。

## 第一次使用｜複製到 Codex

開啟電腦上的 **Codex**，新增一個對話。點下方文字框右上角的複製圖示，將整段文字（含網址）貼到對話框，按送出。若 Codex 詢問是否允許下載或寫入技能資料夾，確認來源是本頁再允許。

```text
請從這個網址安裝 linli-CLtests 到我的個人 Codex 技能，先檢查相容性，裝好後開啟計分板。若已安裝，請保留原有資料直接開啟。
https://github.com/linlipsy2026/linli-CLtests-public
```

看到「學習計分板」就可以選科練習。若 Codex 提示需重啟，請重新開啟 Codex，再輸入下方這句。

### 以後要練習

```text
用 $linli-CLtests 開啟計分板
```

### 有新版怎麼辦？

先交卷、儲存筆記，接著把這段貼進 Codex。每次都用同一個網址，不需要自己找版本號。這個版本需要手動提出更新要求。

```text
請從這個網址檢查 linli-CLtests 有沒有新版。有的話，先在本機備份，保留進度、錯題、收藏、筆記和申論擬答，更新後開啟計分板並核對紀錄。
https://github.com/linlipsy2026/linli-CLtests-public
```

確認計分板的累計題數和筆記都還在，再繼續練習。若看到「已安裝」或「資料夾已存在」，請用上方更新句，先保留舊資料夾。

**使用環境**：已在 Mac 測試，計分板需 Python 3.10 以上。Linux 和 Windows 的 WSL 尚未實測。Windows 原生 Python 缺少本版所需的 Unix 檔案鎖 `fcntl`。請用能操作本機檔案的 Codex。一般 ChatGPT 對話框無法直接安裝到這台電腦。

<details>
<summary>給協助安裝與更新的 Codex：檢查與備份步驟</summary>

- 來源只用本頁公開儲存庫的 main 分支。Skill 在根目錄，安裝名稱為 `linli-CLtests`。確認 Python 3.10 以上能匯入 `fcntl`。先檢查 `~/.agents/skills/linli-CLtests`、`~/.codex/skills/linli-CLtests` 與自訂 CODEX_HOME 下的技能目錄，避免重複安裝。若有多份，先確認使用中的那一份。
- 新裝可用 Codex 的 skill-installer，參數為 `--repo linlipsy2026/linli-CLtests-public --path . --name linli-CLtests`。若下載失敗，可改用 Git 方式取得同一公開來源。先核對 SKILL.md 及程式，再啟動。
- 更新前比對版本與發布檔案內容。若相同就直接開啟。遇未儲存的修改、進行中的考試或本機自行修改的程式，先請使用者處理。停止該份計分板服務後，將舊目錄完整備份在私人位置，放在技能搜尋路徑和 Git 儲存庫以外。備份失敗就停止。
- 在暫存目錄檢查新版，保留原安裝路徑及原本的個人檔案。只替換發布檔案，不直接清空舊目錄。從舊私人庫安裝的版本請用乾淨的公開版檔案更新，在備份中保留舊 Git 歷史，不合併或上傳私人庫。若為乾淨的公開版 Git 工作樹可用 fast-forward 更新。
- 依下方個人檔案清單在本機比對更新前後的檔案，不將內容送出。確認 `python3 quiz.py stats` 與本機儀表板可用，回報版本、備份位置及核對結果。若驗證失敗，保留備份並還原。僅重啟題庫服務，必要時提示使用者自行重啟 Codex。

</details>

每段新對話第一次啟用 Skill，Codex 會先顯示林俐的歡迎詞與回饋信箱。首次開啟時會顯示歡迎視窗。點「選科練習」可以選第一科，或按「先看計分板」自行探索。以後點「使用說明」即可重看。

## 今天要怎麼練？

- **零碎時間**：在「考題搜尋」找一個觀念，先答題或直接看答案。先看過答案再試答不另計分。
- **整科演練**：選屆別和科目，設定 30 或 40 分鐘。交卷前可以檢查待答和不確定的題目。單科模考含 40 題選擇題，依更正規則給分，成績只涵蓋選擇題。
- **錯題複習**：同一題連續答對兩次才移出錯題本。重考會累計作答次數。
- **申論練習**：先寫擬答，再展開考點或比對架構。原始資料沒有官方申論標準答案。AI 提示不做官方評分。
- **AI 練習題**：另有 18 題，每科 3 題，與歷屆試題分開，不列入歷屆成績。

## 資料與隱私

計分板只在本機執行。同一份安裝共用一組學習紀錄。點選 AI 生成解析時，程式會嘗試用已登入的 Codex CLI 處理該題，可能使用帳號額度。背景服務無法使用時，請回到 Codex 對話輸入「解析」並附上畫面中的題目 ID。AI 內容可能有錯，請以原卷及正式更正公告核對。

## 更新時會保留哪些資料？

- `progress.json` 保存作答、進度、錯題與收藏。
- `journal.json` 保存筆記與申論擬答。
- `explanations.json` 保存本機解析，`request.json` 保存最近的解析請求。

如果更新後紀錄看起來不對，請先暫停作答，告訴 Codex「請找到剛剛的備份，先比對資料夾位置和紀錄筆數，再告訴我怎麼還原」。請勿把個人資料夾或備份傳到 GitHub。

## 錯題回報與持續更新

請到 [GitHub Issues](https://github.com/linlipsy2026/linli-CLtests-public/issues) 留下「年度、次別、科目、題號、需要核對的地方」。介面問題請附版本、裝置及重現步驟。截圖請遮住個人筆記和私人網址。每次更新會在[更新紀錄](CHANGELOG.md)列出新增功能、題目修正及資料移轉方式。

[Instagram](https://www.instagram.com/outsidertalk/) · [Threads](https://www.threads.com/@outsidertalk)

## 授權與來源

- **程式碼**：Python、HTML、CSS、JavaScript 及操作文件依 [MIT 授權](LICENSE)開放使用、修改及散布。再散布時請保留授權聲明。
- **歷屆題目**：`bank.json` 收錄的歷屆試題與標準答案來源為[考選部](https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx)。答案如有更正，以考選部最新公告為準。依我國法令舉行的考試試題適用著作權法第 9 條，題中另行引用的第三人素材須分別確認權利。[考選部著作權聲明](https://wwwc.moex.gov.tw/main/content/wfrmContent.aspx?menu_id=102)
- **申論與 AI 資料**：林俐諮商心理師的原創申論架構保留權利。`topics.json`、`practice.json`、`samples.json` 為 AI 整理或生成的非官方參考內容，與作者原稿分開標示。MIT 程式碼授權不涵蓋題庫與這些資料檔。
- **姓名與品牌**：署名用於說明原作者。衍生版本請清楚標示修改者，勿暗示林俐諮商心理師為其他版本背書。
