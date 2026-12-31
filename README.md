# linli-CLtests · 諮商心理師國考題庫

**林俐 諮商心理師製作** · 公開測試版 `v0.1.0-beta.4` · [更新紀錄](CHANGELOG.md)

用 Codex 練習民國 108–114 年的諮商心理師國考。六科共 9 屆，收錄 2,160 題選擇題、113 道申論大題。個人計分板會記住各科表現、收藏和錯題，讓你下次從上次停下的地方繼續。

想直接用瀏覽器複習？[開啟林俐的國考網站](https://linliforcounselingexamination.netlify.app/)。網站與本機 Skill 各自保存進度。

## 第一次使用

只想查題或在手機上練習，點上方的國考網站即可。要使用這份 Skill，請準備 Codex 與 Python 3.10 以上。下載免登入 GitHub。

- **Mac**：已在 macOS 測試。
- **Linux**：可依下方方式試用，尚未實機驗證。
- **Windows**：這一版的計分板用到 Unix 的 `fcntl` 檔案鎖，原生 Windows Python 無法直接執行。已有 WSL 的人可在同一個 Linux 環境安裝 Codex 和 Python 試用，尚未實機驗證。

1. [下載本版 ZIP](https://github.com/linlipsy2026/linli-CLtests-public/releases/download/v0.1.0-beta.4/linli-CLtests-v0.1.0-beta.4.zip)，或到[版本頁](https://github.com/linlipsy2026/linli-CLtests-public/releases)選擇版本。解壓縮後找到含有 `SKILL.md` 的資料夾。
2. 確認含有 `SKILL.md` 的資料夾名稱為 `linli-CLtests`，放到個人技能目錄 `~/.agents/skills/`。若已裝在 `~/.codex/skills/`，請沿用原位置，避免重複安裝。已有同名資料夾請先看下方更新方式。
   - Mac：在 Finder 按 `Command + Shift + G`，輸入上方路徑。
   - Linux：在檔案管理員按 `Ctrl + L`，輸入上方路徑。
   - 若目錄還不存在，可先在終端機執行 `mkdir -p ~/.agents/skills`。
3. 開啟 Codex 新對話，輸入「用 $linli-CLtests 開啟計分板」。若技能清單尚未更新，請重啟 Codex。

也可以在解壓縮的資料夾執行 `python3 dashboard.py`，用瀏覽器開啟終端機顯示的本機網址。使用期間請保持終端機開啟，結束時按 Control+C。

每段新對話第一次啟用 Skill，Codex 會先顯示林俐的歡迎詞與回饋信箱。首次開啟時會顯示歡迎視窗。點「選科練習」可以選第一科，或按「先看計分板」自行探索。以後點「使用說明」即可重看。

## 今天要怎麼練？

- **零碎時間**：在「考題搜尋」找一個觀念，先答題或直接看答案。先看過答案再試答不另計分。
- **整科演練**：選屆別和科目，設定 30 或 40 分鐘。交卷前可以檢查待答和不確定的題目。單科模考含 40 題選擇題，依更正規則給分，成績只涵蓋選擇題。
- **錯題複習**：同一題連續答對兩次才移出錯題本。重考會累計作答次數。
- **申論練習**：先寫擬答，再展開考點或比對架構。原始資料沒有官方申論標準答案。AI 提示不做官方評分。
- **AI 練習題**：另有 18 題，每科 3 題，與歷屆試題分開，不列入歷屆成績。

## 資料與隱私

計分板只在本機執行。同一份安裝共用一組學習紀錄。點選 AI 生成解析時，程式會嘗試用已登入的 Codex CLI 處理該題，可能使用帳號額度。背景服務無法使用時，請回到 Codex 對話輸入「解析」並附上畫面中的題目 ID。AI 內容可能有錯，請以原卷及正式更正公告核對。

## 更新並保留進度

1. 先交卷、儲存筆記，關閉計分板服務。把舊版資料夾複製到私人備份位置。
2. 用新版檔案更新原資料夾，保留下列檔案。若直接換成新版資料夾，請從舊版複製下列現有檔案到新版，再啟動。
   - `progress.json` 保存作答、進度、錯題與收藏。
   - `journal.json` 保存筆記與申論擬答。
   - `explanations.json` 保存本機解析，`request.json` 保存最近的解析請求。
3. 重新啟用 Skill，確認計分板和筆記。若資料有異常，先關閉服務並保留備份。

使用 Git 安裝者可在關閉服務並備份後，於安裝目錄執行 `git pull --ff-only`。個人檔案已加入忽略清單，請勿上傳含學習紀錄的整個安裝目錄。

## 錯題回報與持續更新

請到 [GitHub Issues](https://github.com/linlipsy2026/linli-CLtests-public/issues) 留下「年度、次別、科目、題號、需要核對的地方」。介面問題請附版本、裝置及重現步驟。截圖請遮住個人筆記和私人網址。每次更新會在[更新紀錄](CHANGELOG.md)列出新增功能、題目修正及資料移轉方式。

[Instagram](https://www.instagram.com/outsidertalk/) · [Threads](https://www.threads.com/@outsidertalk)

## 授權與來源

- **程式碼**：Python、HTML、CSS、JavaScript 及操作文件依 [MIT 授權](LICENSE)開放使用、修改及散布。再散布時請保留授權聲明。
- **歷屆題目**：`bank.json` 收錄的歷屆試題與標準答案來源為[考選部](https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx)。答案如有更正，以考選部最新公告為準。依我國法令舉行的考試試題適用著作權法第 9 條，題中另行引用的第三人素材須分別確認權利。[考選部著作權聲明](https://wwwc.moex.gov.tw/main/content/wfrmContent.aspx?menu_id=102)
- **申論與 AI 資料**：林俐諮商心理師的原創申論架構保留權利。`topics.json`、`practice.json`、`samples.json` 為 AI 整理或生成的非官方參考內容，與作者原稿分開標示。MIT 程式碼授權不涵蓋題庫與這些資料檔。
- **姓名與品牌**：署名用於說明原作者。衍生版本請清楚標示修改者，勿暗示林俐諮商心理師為其他版本背書。
