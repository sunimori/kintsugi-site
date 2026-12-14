"""Public website copy. Each COPY list below is written in the order of COLUMNS
(Japanese, English, Korean, Simplified, Traditional); extra_locales.py adds the rest.
At the end, every list is reordered to LANGUAGES, so COPY[key][0] is English."""
# The language menu, shared by every Sunimori site: code, native name, short code, in menu order.
# English is the default. Arabic is written right to left.
LANGUAGES = [('en','English','EN'),('zh-Hans','简体中文','简中'),('zh-Hant','繁體中文','繁中'),('ja','日本語','JA'),
             ('ko','한국어','KO'),('es','Español','ES'),('fr','Français','FR'),('de','Deutsch','DE'),
             ('pt-BR','Português (Brasil)','PT'),('it','Italiano','IT'),('ru','Русский','RU'),('ar','العربية','AR')]
RTL_LANGUAGES = {'ar'}
COLUMNS = ['ja','en','ko','zh-Hans','zh-Hant']
# app-ads.txt: the publisher line exactly as the AdMob console gives it.
APP_ADS = 'google.com, pub-4828780417963807, DIRECT, f08c47fec0942fa0\n'
# The App Store page, without a storefront, so each visitor lands in their own (live 2026-09-26).
STORE_URL = 'https://apps.apple.com/app/id6811162450'
COPY = {
 'title': ['金継 KINTSUGI — 割れた先に、美しさがある。','金継 KINTSUGI — A beautiful way to begin again.','金継 KINTSUGI — 깨어진 자리에서 피어나는 아름다움.','金継 KINTSUGI — 破碎之后，别有新生。','金継 KINTSUGI — 破碎之後，別有新生。'],
 'description': ['指一本で器を継ぎ、工房を育てる。金継ぎを題材にしたiPhoneゲーム、金継 KINTSUGI。App Store で配信中。','Mend pottery with a fingertip, build your workshop, and meet the spirits within. 金継 KINTSUGI is an iPhone game, out now on the App Store.','손끝으로 도자기를 잇고 공방을 가꾸세요. 킨츠기를 소재로 한 iPhone 게임, 金継 KINTSUGI. 지금 App Store에서 만나보세요.','指尖描金，修补器物，经营自己的工房。金継 KINTSUGI，一款以金缮为灵感的 iPhone 游戏，现已登陆 App Store。','指尖描金，修補器物，經營自己的工房。金継 KINTSUGI，一款以金繕為靈感的 iPhone 遊戲，現已登上 App Store。'],
 'skip': ['本文へ','Skip to content','본문으로','跳至正文','跳至正文'],
 'nav_game':['遊び方','The craft','플레이','玩法','玩法'],
 'nav_world':['物語','The world','이야기','故事','故事'],
 'nav_release':['ダウンロード','Download','다운로드','下载','下載'],
 'language':['言語','Language','언어','语言','語言'],
 'menu':['メニュー','Menu','메뉴','菜单','選單'],
 'eyebrow':['指先で継ぐ、小さな物語。','A little craft. A little wonder.','손끝으로 잇는 작은 이야기.','指尖描金，续写器物的故事。','指尖描金，續寫器物的故事。'],
 'hero1':['割れた先に、','Every break.','깨어진 자리,','破碎之后，','破碎之後，'],
 'hero2':['美しさがある。','A new beginning.','새로운 아름다움.','别有新生。','別有新生。'],
 'hero_body':['ひとすじの金で、もう一度。\n器を継ぎ、物語に出会う、あなたの小さな工房。','Follow a seam of gold. Bring a vessel back to life.\nFind a little wonder in the work of your own hands.','한 줄기 금빛으로 다시 한번.\n그릇을 잇고 이야기를 만나는, 당신만의 작은 공방.','以一缕金，续一段缘。\n修补器物，邂逅故事，走进属于你的小小工房。','以一縷金，續一段緣。\n修補器物，邂逅故事，走進屬於你的小小工房。'],
 'explore':['工房をのぞく','Step inside','공방 둘러보기','走进工房','走進工房'],
 'coming':['App Store で配信中','Out now on the App Store','App Store에서 만나보세요','现已登陆 App Store','現已登上 App Store'],
 'scroll':['金継の世界へ','Discover Kintsugi','킨츠기의 세계로','探索金継的世界','探索金継的世界'],
 'intro_label':['01 / 継ぐということ','01 / THE ART OF MENDING','01 / 잇는다는 것','01 / 修补的艺术','01 / 修補的藝術'],
 'intro_title':['傷あとを、\nその器だけの美しさに。','Something broken.\nSomething one of a kind.','깨진 흔적을,\n오직 그 그릇만의 아름다움으로.','让每一道裂痕，\n成为独一无二的风景。','讓每一道裂痕，\n成為獨一無二的風景。'],
 'intro_body':['割れた器を、漆と金で継ぐ「金継ぎ」。その営みを、指先の遊びにしました。ひびをなぞり、金粉をまき、磨き上げる。一器ずつ、あなたの手の跡が残ります。','Kintsugi mends broken pottery with lacquer and gold. Here, that craft becomes play: trace a fracture, dust it with gold, and polish it to a shine. Every vessel carries the mark of your hand.','옻과 금으로 깨진 도자기를 잇는 킨츠기. 그 손길을 놀이로 담았습니다. 균열을 따라 그리고, 금가루를 뿌리고, 윤을 내세요. 그릇마다 당신의 손길이 남습니다.','金缮以漆和金修补破碎的器物。我们把这份手艺化作指尖的游戏：沿裂痕描线、撒上金粉、细细打磨。每一件器物，都留下你的痕迹。','金繕以漆和金修補破碎的器物。我們把這份手藝化作指尖的遊戲：沿裂痕描線、撒上金粉、細細打磨。每一件器物，都留下你的痕跡。'],
 'play_label':['02 / あなたの工房','02 / YOUR LITTLE WORKSHOP','02 / 당신의 작은 공방','02 / 你的工房','02 / 你的工房'],
 'play_title':['ひと筆から、\n広がっていく。','One golden line.\nA world to make your own.','한 번의 붓질에서\n펼쳐지는 세계.','从一笔金线，\n到一方天地。','從一筆金線，\n到一方天地。'],
 'mend':['継ぐ','Mend','잇기','修补','修補'],
 'collect':['集める','Collect','수집','收藏','收藏'],
 'grow':['育てる','Grow','가꾸기','经营','經營'],
 'mend_title':['指一本で、金をつなぐ。','A fingertip becomes a brush.','손끝이 붓이 됩니다.','指尖轻触，金线相连。','指尖輕觸，金線相連。'],
 'mend_body':['光の拍子に合わせて、ひびをなぞる。修繕で腕を磨いたり、時間を気にせず稽古したり。ひと筆の気持ちよさを、何度でも。','Trace the cracks in time with the light. Test your touch in a challenge, or settle into untimed practice. A simple gesture, a satisfying little transformation.','빛의 박자에 맞춰 균열을 따라가세요. 도전 모드로 실력을 시험하거나 시간 제한 없이 연습할 수 있습니다. 작은 손짓으로 느끼는 변화의 즐거움.','跟随光点的节奏，沿着裂痕描金。在挑战中磨练手艺，或在不限时的练习中慢慢体会。简单的一笔，也能带来修复的满足。','跟隨光點的節奏，沿著裂痕描金。在挑戰中磨練手藝，或在不限時的練習中慢慢體會。簡單的一筆，也能帶來修復的滿足。'],
 'collect_title':['一器ずつ、あなたの蔵へ。','A collection with a history.','한 그릇씩, 당신의 소장품으로.','一件一件，藏进时光。','一件一件，藏進時光。'],
 'collect_body':['楽、志野、織部、有田、九谷、そして唐物。さまざまな器を継いで蔵に収め、銘をつける。手をかけた一器を、じっくり眺めて。','Discover Raku, Shino, Oribe, Arita, Kutani and imported wares. Mend them, give them a name, and make room on your shelf for the pieces you love.','라쿠, 시노, 오리베, 아리타, 구타니, 그리고 당물. 다양한 그릇을 수리하고 이름을 붙여 소장하세요. 정성을 들인 한 점을 천천히 감상해 보세요.','乐烧、志野、织部、有田、九谷，还有唐物。修补不同的器形与釉色，为它们题名，让喜爱的器物在收藏中安家。','樂燒、志野、織部、有田、九谷，還有唐物。修補不同的器形與釉色，為它們題名，讓喜愛的器物在收藏中安家。'],
 'grow_title':['工房の先に、町がある。','Your workshop is only the beginning.','공방 너머에는 마을이 있습니다.','工房之外，小镇渐暖。','工房之外，小鎮漸暖。'],
 'grow_body':['注文を受け、器を鑑定し、茶会へ出かける。仕事を重ねれば、町にも少しずつ灯りが戻る。道具や仲間との出会いが、次の一器へつながります。','Take commissions, visit the appraiser, and prepare for a tea gathering. As your craft grows, help rebuild the town and meet the people who call it home.','주문을 받고 감정을 의뢰하고 다회에 참여하세요. 솜씨가 자랄수록 마을에도 조금씩 온기가 돌아옵니다. 도구와 동료와의 만남이 다음 그릇으로 이어집니다.','接下委托，鉴赏器物，筹备茶会。随着手艺精进，帮助小镇重建，与住在这里的人们相识，让下一件作品有了新的期待。','接下委託，鑑賞器物，籌備茶會。隨著手藝精進，幫助小鎮重建，與住在這裡的人們相識，讓下一件作品有了新的期待。'],
 'screens_note':['実際のゲーム画面です。最新版とは細部が異なる場合があります。','Actual in-game screens. Details may differ from the latest version.','실제 게임 화면입니다. 최신 버전과 세부 사항이 다를 수 있습니다.','画面来自实际游戏，细节可能与最新版本略有不同。','畫面來自實際遊戲，細節可能與最新版本略有不同。'],
 'world_label':['03 / 器に宿るもの','03 / SPIRITS IN THE CERAMIC','03 / 그릇에 깃든 존재','03 / 器物有灵','03 / 器物有靈'],
 'world_title':['長く愛されたものには、\n心が宿る。','Some things hold\nmore than memories.','오래 사랑받은 물건에는\n마음이 깃듭니다.','被长久珍爱的器物，\n也会拥有自己的心。','被長久珍愛的器物，\n也會擁有自己的心。'],
 'world_body':['器から目覚める、個性豊かな付喪神たち。案内役の「継」をはじめ、それぞれの物語、それぞれの得意技。あなたの工房に、頼もしい仲間が増えていきます。','Meet the tsukumogami: spirits that awaken in cherished objects. With Tsugi as your guide, discover their stories and talents, and welcome a little more life into your workshop.','소중한 물건에서 깨어난 정령, 쓰쿠모가미를 만나세요. 안내역 츠기와 함께 저마다의 이야기와 재능을 알아가며 공방의 동료를 늘려 보세요.','与从器物中苏醒的付丧神相遇。在向导「继」的陪伴下，了解他们的故事与专长，让工房里多一些温暖的伙伴。','與從器物中甦醒的付喪神相遇。在嚮導「繼」的陪伴下，了解他們的故事與專長，讓工房裡多一些溫暖的夥伴。'],
 'tsugi':['継 — 工房の案内役','TSUGI — YOUR GUIDE','츠기 — 공방의 안내역','继 — 工房向导','繼 — 工房嚮導'],
 'spirit_note':['器を継ぐ。縁も、つながる。','Mend a vessel. Find a kindred spirit.','그릇을 잇고, 인연을 만나다.','修补的是器物，结下的是缘分。','修補的是器物，結下的是緣分。'],
 'usurai':['薄氷','Usurai','살얼음','薄冰','薄冰'],
 'hido':['火童','Hido','화동','火童','火童'],
 'botan':['牡丹姫','Botan-hime','모란희','牡丹姬','牡丹姬'],
 'release_label':['次の一器は、あなたの手で。','THE NEXT CHAPTER IS IN YOUR HANDS.','다음 그릇은, 당신의 손으로.','下一件器物，等你执笔。','下一件器物，等你執筆。'],
 'release_title':['さあ、\n継ぎはじめよう。','Ready when\nyou are.','자,\n이어 볼까요.','来吧，\n开始修补。','來吧，\n開始修補。'],
 'release_body':['金継 KINTSUGI は App Store で配信中です。iOS 17 以降の iPhone で、無料で遊べます。','金継 KINTSUGI is out now on the App Store. It’s free, for iPhone with iOS 17 or later.','金継 KINTSUGI가 App Store에 출시되었습니다. iOS 17 이상의 iPhone에서 무료로 즐길 수 있습니다.','金継 KINTSUGI 现已在 App Store 上架，可在 iOS 17 及以上的 iPhone 上免费游玩。','金継 KINTSUGI 現已在 App Store 上架，可在 iOS 17 以上的 iPhone 免費遊玩。'],
 'status':['App Store で配信中 · 無料','AVAILABLE NOW · FREE ON THE APP STORE','App Store 출시 · 무료','App Store 上架中 · 免费','App Store 上架中 · 免費'],
 'support':['サポート','Support','지원','支持','支援'],
 'privacy':['プライバシー','Privacy','개인정보','隐私','隱私'],
 'studio':['Sunimori のアプリ','More from Sunimori','Sunimori의 앱','更多 Sunimori 应用','更多 Sunimori 應用'],
 'footer_note':['ひとつひとつ、心をこめて。','Made with care, one detail at a time.','하나하나, 마음을 담아.','每一处细节，都用心相待。','每一處細節，都用心相待。'],
 'back':['ホームへ戻る','Back to the workshop','홈으로','返回首页','返回首頁'],
 'support_title':['お手伝いできることは、\nありますか。','A helping hand.','무엇을 도와드릴까요?','有什么可以帮你？','有什麼可以幫你？'],
 'support_intro':['ゲームについてのご質問や不具合のご報告は、Sunimori までご連絡ください。','For questions about the game or to report a problem, get in touch with Sunimori.','게임 문의나 문제 신고는 Sunimori로 연락해 주세요.','关于游戏的问题或遇到的故障，欢迎联系 Sunimori。','關於遊戲的問題或遇到的故障，歡迎聯絡 Sunimori。'],
 'faq_release':['どこからダウンロードできますか？','Where can I download it?','어디서 다운로드할 수 있나요?','在哪里可以下载？','在哪裡可以下載？'],
 'faq_device':['対応する端末は？','Which devices does it support?','어떤 기기를 지원하나요?','支持哪些设备？','支援哪些裝置？'],
 'faq_device_body':['iOS 17 以降の iPhone に対応しています。','Kintsugi runs on iPhone with iOS 17 or later.','iOS 17 이상의 iPhone을 지원합니다.','支持 iOS 17 及以上版本的 iPhone。','支援 iOS 17 以上版本的 iPhone。'],
 'download':['App Store で見る','View on the App Store','App Store에서 보기','前往 App Store','前往 App Store'],
 'faq_release_body':['App Store から無料でダウンロードできます（一部の国・地域を除く）。','Kintsugi is free on the App Store (not available in every country or region).','App Store에서 무료로 다운로드할 수 있습니다(일부 국가 및 지역 제외).','可在 App Store 免费下载（部分国家和地区除外）。','可在 App Store 免費下載（部分國家和地區除外）。'],
 'faq_lang':['対応言語は？','Which languages does it support?','어떤 언어를 지원하나요?','支持哪些语言？','支援哪些語言？'],
 'faq_lang_body':['日本語、英語、韓国語、簡体字中国語、繁体字中国語、スペイン語、フランス語、ドイツ語、イタリア語、ポルトガル語（ブラジル）、ロシア語の11言語に対応しています。','The game supports 11 languages: Japanese, English, Korean, Simplified Chinese, Traditional Chinese, Spanish, French, German, Italian, Brazilian Portuguese and Russian.','일본어, 영어, 한국어, 중국어 간체, 중국어 번체, 스페인어, 프랑스어, 독일어, 이탈리아어, 포르투갈어(브라질), 러시아어의 11개 언어를 지원합니다.','支持日语、英语、韩语、简体中文、繁体中文、西班牙语、法语、德语、意大利语、葡萄牙语（巴西）和俄语，共 11 种语言。','支援日語、英語、韓語、簡體中文、繁體中文、西班牙語、法語、德語、義大利語、葡萄牙語（巴西）與俄語，共 11 種語言。'],
 'contact_title':['お問い合わせ','Contact us','문의하기','联系我们','聯絡我們'],
 'contact_body':['不具合の場合は、端末名、iOS バージョン、アプリのバージョン、起きたことをお知らせください。個人情報やパスワードは送らないでください。','If reporting a problem, include your device model, iOS version, app version and what happened. Please do not send passwords or other sensitive information.','문제 신고 시 기기 모델, iOS 버전, 앱 버전과 발생한 상황을 알려 주세요. 비밀번호나 민감한 정보는 보내지 마세요.','报告问题时，请附上设备型号、iOS 版本、应用版本和问题描述。请勿发送密码或其他敏感信息。','回報問題時，請附上裝置型號、iOS 版本、應用程式版本和問題描述。請勿傳送密碼或其他敏感資訊。'],
 'privacy_title':['プライバシーについて','Privacy, thoughtfully.','개인정보 안내','关于隐私','關於隱私'],
 'updated':['更新日：2026年9月26日','Updated September 26, 2026','업데이트: 2026년 9월 26일','更新于 2026 年 9 月 26 日','更新於 2026 年 9 月 26 日'],
 'privacy_intro':['このポリシーは、iPhone アプリ「金継 KINTSUGI」と本ウェブサイトにおける情報の取り扱いを説明します。どちらも Sunimori が制作しています。ゲームには独自のアカウントやゲームサーバーはありません。','This policy explains how the 金継 KINTSUGI app for iPhone and this website handle information. Both are made by Sunimori. The game has no accounts or game servers of its own.','이 방침은 iPhone 앱 「金継 KINTSUGI」와 이 웹사이트에서 정보를 어떻게 다루는지 설명합니다. 둘 다 Sunimori가 만듭니다. 게임에는 자체 계정이나 게임 서버가 없습니다.','本政策说明 iPhone 应用「金継 KINTSUGI」和本网站如何处理信息。二者均由 Sunimori 制作。游戏本身没有账号，也没有游戏服务器。','本政策說明 iPhone 應用程式「金継 KINTSUGI」與本網站如何處理資訊。兩者皆由 Sunimori 製作。遊戲本身沒有帳號，也沒有遊戲伺服器。'],
 'p_site':['このウェブサイト','This website','이 웹사이트','此网站','此網站'],
 'p_site_body':['アクセス解析、広告トラッカー、アカウント登録、入力フォームは使用していません。選んだ言語だけをブラウザ内に保存します。ページの配信には GitHub Pages を利用しており、GitHub がセキュリティなどの目的で IP アドレス等のアクセス情報を記録する場合があります。','We do not use analytics, advertising trackers, accounts or submission forms on this website. Your chosen language is saved locally in your browser. GitHub Pages hosts these pages; GitHub may record request information, including IP addresses, for security and operational purposes.','이 웹사이트에는 분석 도구, 광고 추적기, 계정 또는 제출 양식이 없습니다. 선택한 언어만 브라우저에 저장합니다. 호스팅 제공자인 GitHub Pages는 보안 및 운영 목적으로 IP 주소 등의 요청 정보를 기록할 수 있습니다.','本网站不使用流量分析、广告追踪、账号注册或提交表单。选择的语言仅保存在浏览器本地。页面由 GitHub Pages 托管，GitHub 可能出于安全与运营目的记录 IP 地址等访问信息。','本網站不使用流量分析、廣告追蹤、帳號註冊或提交表單。選擇的語言僅儲存在瀏覽器本機。頁面由 GitHub Pages 託管，GitHub 可能基於安全與營運目的記錄 IP 位址等存取資訊。'],
 'p_game':['ゲーム','The game','게임','游戏','遊戲'],
 'p_game_body':['進行状況、設定、仕上げた作品は端末内にのみ保存します。ゲームはプレイ記録や診断情報を残しません。バックアップや作品の画像は、ご自身で書き出したり共有したりしない限り端末の外に出ません。アクセス解析サービスは使わず、トラッキングの許可も求めないため、端末の広告識別子（IDFA）を読み取ることはありません。Game Center にサインインしている間は（設定でオフにできます）、スコアと段位の達成項目が Apple に送信され、Apple のプライバシーポリシーに従って扱われます。','Your progress, settings and finished works are stored only on your device. The game keeps no play logs or diagnostics, and backups and images of your works leave your device only if you export or share them yourself. The game uses no analytics service and never asks for permission to track you, so it cannot read your device’s advertising identifier (IDFA). While you are signed in to Game Center (you can turn it off in Settings), your scores and rank achievements are sent to Apple and handled under Apple’s privacy policy.','진행 상황, 설정, 완성한 작품은 기기에만 저장됩니다. 게임은 플레이 기록이나 진단 정보를 남기지 않으며, 백업과 작품 이미지는 직접 내보내거나 공유하지 않는 한 기기 밖으로 나가지 않습니다. 분석 서비스를 사용하지 않고 추적 허용도 요청하지 않으므로 기기의 광고 식별자(IDFA)를 읽지 않습니다. Game Center에 로그인되어 있는 동안에는(설정에서 끌 수 있습니다) 점수와 목표 달성 기록이 Apple로 전송되며 Apple의 개인정보 처리방침에 따라 처리됩니다.','游戏进度、设置和完成的作品只保存在你的设备上。游戏不会记录游玩日志或诊断信息；除非你自己导出或分享，备份和作品图片都不会离开设备。游戏不使用任何统计分析服务，也不会请求追踪许可，因此无法读取设备的广告标识符（IDFA）。登录 Game Center 期间（可在设置中关闭），分数和段位成就会发送给 Apple，并按照 Apple 的隐私政策处理。','遊戲進度、設定與完成的作品只儲存在你的裝置上。遊戲不會記錄遊玩日誌或診斷資訊；除非你自行匯出或分享，備份與作品圖片都不會離開裝置。遊戲不使用任何分析服務，也不會請求追蹤許可，因此無法讀取裝置的廣告識別碼（IDFA）。登入 Game Center 期間（可在設定中關閉），分數與段位成就會傳送給 Apple，並依照 Apple 的隱私權政策處理。'],
 'p_ads':['リワード広告（Google AdMob）','Rewarded ads (Google AdMob)','보상형 광고(Google AdMob)','激励广告（Google AdMob）','獎勵廣告（Google AdMob）'],
 'p_ads_body':['広告は、報酬を受け取るためにご自身で視聴を選んだときだけ表示されます。広告は Google AdMob が提供します。広告のリクエストや表示の際、Google は IP アドレス（おおよその位置の推定に使用）、端末とアプリの情報、同じ開発元のアプリ内に限られる識別子（ベンダー識別子など）、表示された広告とその操作、パフォーマンスとクラッシュのデータを収集することがあります。Google はこれらを、広告の配信と効果測定、許可された範囲でのパーソナライズ、同じ広告の表示回数の制限、不正や悪用の防止に利用します。欧州経済領域・英国・スイスなど法律で求められる地域では、広告をリクエストする前に Google の同意メッセージで選択を伺います。選択は「設定」→「広告のプライバシー設定」からいつでも変更できます。プライバシー法が施行されている米国の州では、同じ設定から、広告のための個人情報の販売・共有を拒否（オプトアウト）できます。広告は全年齢向けの内容に限定しており、不適切な広告は「設定」またはメールで報告できます。','An ad appears only when you choose to watch one for a reward. Ads are provided by Google AdMob. When an ad is requested or shown, Google may collect your IP address (used to estimate your approximate location), device and app information, identifiers limited to this developer’s apps (such as the identifier for vendors), the ads you see and how you interact with them, and performance and crash data. Google uses this to deliver and measure ads, personalize them where permitted, limit repeats, and prevent fraud and abuse. Where the law requires it, including in the EEA, the UK and Switzerland, Google’s consent message asks for your choice before ads are requested, and you can change it at any time in Settings → Advertising privacy choices. In US states with privacy laws, you can opt out of the sale or sharing of your information for advertising in the same place. Ads are limited to content suitable for all ages, and you can report an inappropriate ad in Settings or by email.','광고는 보상을 받기 위해 직접 시청을 선택했을 때만 표시됩니다. 광고는 Google AdMob이 제공합니다. 광고를 요청하거나 표시할 때 Google은 IP 주소(대략적인 위치 추정에 사용), 기기 및 앱 정보, 같은 개발사의 앱 안에서만 쓰이는 식별자(공급업체 식별자 등), 표시된 광고와 그 상호작용, 성능 및 충돌 데이터를 수집할 수 있습니다. Google은 이를 광고 제공과 성과 측정, 허용된 범위의 맞춤화, 반복 노출 제한, 사기 및 악용 방지에 사용합니다. 유럽경제지역, 영국, 스위스 등 법이 요구하는 지역에서는 광고를 요청하기 전에 Google 동의 메시지로 선택을 묻고, 선택은 설정 → 광고 개인정보 선택에서 언제든지 바꿀 수 있습니다. 개인정보 보호법이 시행 중인 미국 주에서는 같은 곳에서 광고 목적의 개인정보 판매·공유를 거부할 수 있습니다. 광고는 모든 연령에 적합한 콘텐츠로 제한되며, 부적절한 광고는 설정이나 이메일로 신고할 수 있습니다.','只有当你为了获得奖励而主动选择观看时，才会显示广告。广告由 Google AdMob 提供。请求或展示广告时，Google 可能收集你的 IP 地址（用于推测大致位置）、设备和应用信息、仅限同一开发者的应用使用的标识符（例如供应商标识符）、你看到的广告及互动情况，以及性能和崩溃数据。Google 将这些信息用于投放和衡量广告、在获得许可的范围内个性化广告、限制重复展示，以及防范欺诈和滥用。在欧洲经济区、英国和瑞士等法律有要求的地区，请求广告前会先通过 Google 的同意消息征求你的选择，之后可随时在「设置」→「广告隐私选项」中更改。在已施行隐私法的美国各州，你也可以在同一位置选择退出为广告目的出售或共享个人信息。广告仅限适合所有年龄的内容；遇到不当广告，可在「设置」中或通过邮件举报。','只有在你為了獲得獎勵而主動選擇觀看時，才會顯示廣告。廣告由 Google AdMob 提供。請求或顯示廣告時，Google 可能蒐集你的 IP 位址（用於推估大略位置）、裝置與應用程式資訊、僅限同一開發者的應用程式使用的識別碼（例如供應商識別碼）、你看到的廣告與互動情形，以及效能與當機資料。Google 會將這些資訊用於投放與衡量廣告、在獲得許可的範圍內提供個人化廣告、限制重複顯示，以及防範詐欺與濫用。在歐洲經濟區、英國與瑞士等法律有要求的地區，請求廣告前會先透過 Google 的同意訊息詢問你的選擇，之後可隨時在「設定」→「廣告隱私選項」中變更。在已施行隱私法的美國各州，你也可以在同一位置選擇退出為廣告目的出售或分享個人資訊。廣告僅限適合所有年齡的內容；遇到不當廣告，可在「設定」中或透過郵件檢舉。'],
 'p_rights':['選択・保存期間・削除','Your choices, retention and deletion','선택, 보관 기간 및 삭제','你的选择、保存期限与删除','你的選擇、保存期限與刪除'],
 'p_rights_body':['端末内のゲームデータは、削除するかアプリを削除するまで端末に残り、当方が受け取ることはありません。Google と Apple は、受け取った情報をそれぞれのプライバシーポリシーに従って扱い、本ポリシーと同等以上の水準で保護します。お問い合わせのメールは、対応に必要な期間だけ保管します。当方が保有する情報の確認・訂正・削除や、同意の撤回をご希望の場合はメールでご連絡ください。欧州経済領域または英国にお住まいの方は、お住まいの地域のデータ保護機関に苦情を申し立てることもできます。本ゲームは13歳未満の子どもを対象としていません。本ポリシーを変更した場合は、このページと更新日を改めます。','Game data on your device stays there until you delete it or the app; we never receive it. Google and Apple keep the information they receive under their own privacy policies, which protect it to at least the standard described here. We keep support emails only as long as needed to help you. To ask about, correct or delete information we hold, or to withdraw your consent, email us. If you live in the EEA or the UK, you may also lodge a complaint with your data protection authority. The game is not directed at children under 13. If this policy changes, we will update this page and its date.','기기에 저장된 게임 데이터는 직접 삭제하거나 앱을 삭제할 때까지 기기에 남으며, 저희가 받는 일은 없습니다. Google과 Apple은 받은 정보를 각자의 개인정보 처리방침에 따라 다루며, 이 방침과 같거나 더 높은 수준으로 보호합니다. 문의 이메일은 도움을 드리는 데 필요한 기간에만 보관합니다. 저희가 보유한 정보의 확인·정정·삭제나 동의 철회를 원하시면 이메일로 연락해 주세요. 유럽경제지역 또는 영국에 거주하시는 경우 해당 지역의 데이터 보호 기관에 민원을 제기할 수도 있습니다. 이 게임은 13세 미만 어린이를 대상으로 하지 않습니다. 방침이 바뀌면 이 페이지와 날짜를 업데이트합니다.','设备上的游戏数据会一直保留，直到你删除它或删除应用；我们不会收到这些数据。Google 和 Apple 按照各自的隐私政策处理所收到的信息，并提供不低于本政策的保护。支持邮件只在帮助你所需的期间内保留。如需查询、更正或删除我们持有的信息，或撤回同意，请发邮件联系我们。如果你居住在欧洲经济区或英国，也可以向当地的数据保护机构投诉。本游戏并非面向 13 岁以下儿童。本政策如有变更，我们会更新此页面及日期。','裝置上的遊戲資料會一直保留，直到你刪除它或刪除應用程式；我們不會收到這些資料。Google 與 Apple 依照各自的隱私權政策處理所收到的資訊，並提供不低於本政策的保護。支援郵件只在協助你所需的期間內保留。如需查詢、更正或刪除我們持有的資訊，或撤回同意，請來信聯絡我們。如果你居住在歐洲經濟區或英國，也可以向當地的資料保護機關提出申訴。本遊戲並非以未滿 13 歲的兒童為對象。本政策如有變更，我們會更新此頁面與日期。'],
 'p_email':['お問い合わせの情報','When you contact us','문의 시 제공하는 정보','当你联系我们','當你聯絡我們'],
 'p_email_body':['メールでご連絡いただいた場合、返信と問題の調査のためにメールアドレスとお送りいただいた内容を利用します。削除のご依頼も同じ窓口へお送りください。','If you email us, we use your email address and the information you provide to reply and investigate your request. You can use the same address to request deletion of your support correspondence.','이메일로 문의하시면 답변과 문제 조사를 위해 이메일 주소와 제공하신 내용을 사용합니다. 문의 기록 삭제 요청도 같은 주소로 보내실 수 있습니다.','通过邮件联系我们时，我们会使用你的邮箱地址和提供的信息来回复及调查问题。你也可以通过同一邮箱申请删除相关支持邮件。','透過郵件聯絡我們時，我們會使用你的信箱地址和提供的資訊來回覆及調查問題。你也可以透過同一信箱申請刪除相關支援郵件。'],
 'github_privacy':['GitHub のプライバシーステートメント','GitHub Privacy Statement','GitHub 개인정보처리방침','GitHub 隐私声明','GitHub 隱私聲明'],
 'google_privacy':['Google のサービスを使用するアプリから収集した情報の Google による使用','How Google uses information from apps that use its services','Google 서비스를 사용하는 앱의 정보를 Google이 사용하는 방식','Google 如何使用来自使用其服务的应用的信息','Google 如何使用來自採用其服務之應用程式的資訊'],
 'apple_privacy':['Apple のプライバシーポリシー','Apple Privacy Policy','Apple 개인정보 처리방침','Apple 隐私政策','Apple 隱私權政策'],
 'not_found':['このページは見つかりませんでした。','This page could not be found.','페이지를 찾을 수 없습니다.','没有找到此页面。','沒有找到此頁面。']
}

from extra_locales import EXTRA
for code in EXTRA:
    assert EXTRA[code].keys() == COPY.keys(), (code, COPY.keys() - EXTRA[code].keys(), EXTRA[code].keys() - COPY.keys())
    for key in COPY:
        COPY[key].append(EXTRA[code][key])
    COLUMNS.append(code)
assert sorted(COLUMNS) == sorted(c for c, _, _ in LANGUAGES), COLUMNS
COPY = {key: [values[COLUMNS.index(c)] for c, _, _ in LANGUAGES] for key, values in COPY.items()}
