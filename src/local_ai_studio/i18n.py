# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""10 大语言界面文案。工具名中英双语，其余语言回退英文。"""
LANGS = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]
DEFAULT_LANG = "zh-CN"

_ALIASES = {"zh": "zh-CN", "zh-cn": "zh-CN", "zh-tw": "zh-CN", "en-us": "en",
            "en-gb": "en", "ja-jp": "ja", "ko-kr": "ko", "pt-br": "pt"}


def normalize_lang(lang):
    if not lang:
        return DEFAULT_LANG
    key = str(lang).strip().lower().replace("_", "-")
    if key in _ALIASES:
        return _ALIASES[key]
    for code in LANGS:
        if code.lower() == key or key.startswith(code.lower() + "-"):
            return code
    return DEFAULT_LANG


def detect_lang():
    import locale
    try:
        return normalize_lang(locale.getlocale()[0] or "")
    except Exception:
        return DEFAULT_LANG


# key: [zh-CN, en, ja, ko, es, fr, de, pt, ru, ar]
_ROWS = {
 "app_name": ["本地AI工具箱", "Local AI Studio", "ローカルAIツール箱", "로컬 AI 도구함", "Estudio de IA local", "Studio IA local", "Lokales KI-Studio", "Estúdio de IA local", "Локальная ИИ-студия", "استوديو الذكاء الاصطناعي المحلي"],
 "discover": ["发现", "Discover", "発見", "탐색", "Descubrir", "Découvrir", "Entdecken", "Descobrir", "Обзор", "اكتشف"],
 "create": ["创作", "Create", "創作", "창작", "Crear", "Créer", "Erstellen", "Criar", "Создание", "إنشاء"],
 "video": ["视频剪辑", "Video Editing", "動画編集", "영상 편집", "Editar vídeo", "Montage vidéo", "Videoschnitt", "Editar vídeo", "Монтаж видео", "تحرير الفيديو"],
 "image": ["图像", "Image", "画像", "이미지", "Imagen", "Image", "Bild", "Imagem", "Изображения", "الصور"],
 "audio": ["音频", "Audio", "音声", "오디오", "Audio", "Audio", "Audio", "Áudio", "Аудио", "الصوت"],
 "office": ["效率办公", "Productivity", "効率", "생산성", "Productividad", "Productivité", "Produktivität", "Produtividade", "Продуктивность", "الإنتاجية"],
 "evolve": ["记忆进化", "Memory & Evolution", "記憶と進化", "기억과 진화", "Memoria y evolución", "Mémoire et évolution", "Gedächtnis & Evolution", "Memória e evolução", "Память и эволюция", "الذاكرة والتطور"],
 "my_pc": ["我的电脑", "My Computer", "このパソコン", "내 컴퓨터", "Mi equipo", "Mon ordinateur", "Mein Computer", "Meu computador", "Мой компьютер", "جهازي"],
 "search_ph": ["搜索工具…", "Search tools…", "ツールを検索…", "도구 검색…", "Buscar herramientas…", "Rechercher…", "Tools suchen…", "Buscar ferramentas…", "Поиск инструментов…", "ابحث عن أدوات…"],
 "ready": ["可用", "Ready", "利用可能", "사용 가능", "Listo", "Prêt", "Bereit", "Pronto", "Готово", "جاهز"],
 "need_model": ["需下载模型", "Model needed", "モデルが必要", "모델 필요", "Falta modelo", "Modèle requis", "Modell nötig", "Modelo necessário", "Нужна модель", "يلزم نموذج"],
 "need_engine": ["需安装引擎", "Engine needed", "エンジンが必要", "엔진 필요", "Falta motor", "Moteur requis", "Engine nötig", "Motor necessário", "Нужен движок", "يلزم محرك"],
 "too_heavy": ["配置不够", "Too heavy", "性能不足", "사양 부족", "Equipo insuficiente", "Trop lourd", "Zu schwer", "Pesado demais", "Слабое железо", "الجهاز غير كافٍ"],
 "slow_ok": ["能跑·较慢", "Runs · slow", "動作·遅い", "실행·느림", "Funciona · lento", "Fonctionne · lent", "Läuft · langsam", "Funciona · lento", "Работает · медленно", "يعمل · بطيء"],
 "open_tool": ["打开", "Open", "開く", "열기", "Abrir", "Ouvrir", "Öffnen", "Abrir", "Открыть", "افتح"],
 "run": ["运行", "Run", "実行", "실행", "Ejecutar", "Lancer", "Ausführen", "Executar", "Запуск", "تشغيل"],
 "input_ph": ["输入你的想法、文案或需求…", "Type your idea, text or request…", "アイデアや文章を入力…", "아이디어나 내용을 입력…", "Escribe tu idea o texto…", "Saisissez votre idée…", "Idee oder Text eingeben…", "Digite sua ideia…", "Введите идею или текст…", "اكتب فكرتك…"],
 "result": ["结果", "Result", "結果", "결과", "Resultado", "Résultat", "Ergebnis", "Resultado", "Результат", "النتيجة"],
 "copy": ["复制", "Copy", "コピー", "복사", "Copiar", "Copier", "Kopieren", "Copiar", "Копировать", "نسخ"],
 "good": ["好用", "Good", "良い", "좋아요", "Bien", "Bien", "Gut", "Bom", "Хорошо", "جيد"],
 "bad": ["不好用", "Not good", "微妙", "별로", "Mal", "Pas bien", "Schlecht", "Ruim", "Плохо", "غير جيد"],
 "optimize_prompt": ["优化提示词", "Optimize prompt", "プロンプト最適化", "프롬프트 최적화", "Optimizar prompt", "Optimiser le prompt", "Prompt optimieren", "Otimizar prompt", "Улучшить промпт", "تحسين الموجّه"],
 "model": ["模型", "Model", "モデル", "모델", "Modelo", "Modèle", "Modell", "Modelo", "Модель", "النموذج"],
 "recommended": ["为你推荐", "Recommended for you", "おすすめ", "추천", "Recomendado", "Recommandé", "Empfohlen", "Recomendado", "Рекомендуется", "موصى به"],
 "redetect": ["重新检测", "Re-detect", "再検出", "다시 감지", "Detectar de nuevo", "Redétecter", "Neu erkennen", "Detectar de novo", "Обновить", "إعادة الكشف"],
 "memory": ["记忆", "Memory", "記憶", "기억", "Memoria", "Mémoire", "Gedächtnis", "Memória", "Память", "الذاكرة"],
 "knowledge": ["知识库", "Knowledge", "知識", "지식", "Conocimiento", "Connaissances", "Wissen", "Conhecimento", "Знания", "المعرفة"],
 "level": ["进化等级", "Evolution level", "進化レベル", "진화 레벨", "Nivel de evolución", "Niveau d'évolution", "Evolutionsstufe", "Nível de evolução", "Уровень эволюции", "مستوى التطور"],
 "all_local": ["全部在本机运行，不上传", "Runs fully on this computer", "すべてローカル実行", "전부 로컬 실행", "Todo local", "Tout en local", "Alles lokal", "Tudo local", "Всё локально", "كل شيء محلي"],
 "tab_home": ["首页", "Home", "ホーム", "홈", "Inicio", "Accueil", "Start", "Início", "Главная", "الرئيسية"],
 "tab_tools": ["工具", "Tools", "ツール", "도구", "Herramientas", "Outils", "Tools", "Ferramentas", "Инструменты", "الأدوات"],
 "tab_me": ["我的", "Me", "マイ", "내 정보", "Yo", "Moi", "Ich", "Eu", "Я", "حسابي"],
 "m_ask": ["想让本地 AI 做什么？", "What should local AI do?", "ローカルAIに何をさせますか？", "로컬 AI에게 무엇을 시킬까요?", "¿Qué debe hacer la IA local?", "Que doit faire l'IA locale ?", "Was soll die lokale KI tun?", "O que a IA local deve fazer?", "Что поручить локальному ИИ?", "ماذا يفعل الذكاء المحلي؟"],
 "m_ask_ph": ["问点什么，或交代一件事…", "Ask anything, or hand over a task…", "質問や依頼を入力…", "질문이나 일을 맡겨 보세요…", "Pregunta o encarga una tarea…", "Posez une question ou confiez une tâche…", "Frage stellen oder Aufgabe übergeben…", "Pergunte ou passe uma tarefa…", "Спросите или поручите задачу…", "اسأل أو كلّف بمهمة…"],
 "m_fav": ["常用工具", "Favorites", "よく使うツール", "자주 쓰는 도구", "Favoritos", "Favoris", "Favoriten", "Favoritos", "Избранное", "المفضلة"],
 "m_connected": ["已连家里电脑", "Connected to home computer", "家のパソコンに接続済み", "집 컴퓨터 연결됨", "Conectado al equipo de casa", "Connecté à l'ordinateur maison", "Mit Heimcomputer verbunden", "Conectado ao computador de casa", "Подключено к домашнему ПК", "متصل بحاسوب المنزل"],
 "m_send": ["发送", "Send", "送信", "보내기", "Enviar", "Envoyer", "Senden", "Enviar", "Отправить", "إرسال"],
 "file_path": ["文件路径（视频/图片/音频）", "File path (video/image/audio)", "ファイルパス", "파일 경로", "Ruta del archivo", "Chemin du fichier", "Dateipfad", "Caminho do arquivo", "Путь к файлу", "مسار الملف"],
 "back": ["返回", "Back", "戻る", "뒤로", "Atrás", "Retour", "Zurück", "Voltar", "Назад", "رجوع"],
 "download_model": ["下载推荐模型", "Download model", "モデルを入手", "모델 다운로드", "Descargar modelo", "Télécharger le modèle", "Modell laden", "Baixar modelo", "Скачать модель", "تنزيل النموذج"],
 "working": ["处理中…", "Working…", "処理中…", "처리 중…", "Procesando…", "En cours…", "Arbeitet…", "Processando…", "Обработка…", "جارٍ العمل…"],
 "learned": ["已记住，下次更懂你", "Saved — smarter next time", "覚えました", "기억했어요", "Guardado", "Mémorisé", "Gespeichert", "Salvo", "Запомнено", "تم الحفظ"],
 "editor": ["专业剪辑", "Pro Editor", "プロ編集", "프로 편집", "Editor pro", "Éditeur pro", "Pro-Editor", "Editor pro", "Про-редактор", "المحرر الاحترافي"],
 "media_bin": ["素材库", "Media", "素材", "미디어", "Medios", "Médias", "Medien", "Mídia", "Медиа", "الوسائط"],
 "add_media": ["添加素材", "Add media", "素材を追加", "미디어 추가", "Añadir medio", "Ajouter un média", "Medium hinzufügen", "Adicionar mídia", "Добавить медиа", "إضافة وسائط"],
 "load_demo": ["载入示例工程", "Load demo project", "サンプルを開く", "예제 열기", "Cargar ejemplo", "Charger l'exemple", "Demo laden", "Carregar exemplo", "Открыть пример", "فتح المثال"],
 "export_video": ["导出成片", "Export", "書き出し", "내보내기", "Exportar", "Exporter", "Exportieren", "Exportar", "Экспорт", "تصدير"],
 "inspector": ["属性", "Inspector", "プロパティ", "속성", "Propiedades", "Propriétés", "Eigenschaften", "Propriedades", "Свойства", "الخصائص"],
 "transition": ["转场", "Transition", "トランジション", "전환", "Transición", "Transition", "Übergang", "Transição", "Переход", "انتقال"],
 "grade": ["调色", "Color grade", "カラー", "색보정", "Color", "Étalonnage", "Farbkorrektur", "Cor", "Цветокоррекция", "تصحيح الألوان"],
 "subtitles": ["字幕", "Subtitles", "字幕", "자막", "Subtítulos", "Sous-titres", "Untertitel", "Legendas", "Субтитры", "الترجمة"],
 "split_clip": ["在播放头分割", "Split at playhead", "再生位置で分割", "재생 위치에서 분할", "Dividir aquí", "Diviser ici", "Hier teilen", "Dividir aqui", "Разрезать здесь", "تقسيم هنا"],
 "delete_clip": ["删除片段", "Delete clip", "クリップを削除", "클립 삭제", "Eliminar clip", "Supprimer le clip", "Clip löschen", "Excluir clipe", "Удалить клип", "حذف المقطع"],
 "painter": ["专业绘画", "Pro Painter", "プロ描画", "프로 페인팅", "Pintura pro", "Peinture pro", "Pro-Malen", "Pintura pro", "Про-рисование", "الرسم الاحترافي"],
 "layers": ["图层", "Layers", "レイヤー", "레이어", "Capas", "Calques", "Ebenen", "Camadas", "Слои", "الطبقات"],
 "add_text": ["添加文字", "Add text", "テキスト追加", "텍스트 추가", "Añadir texto", "Ajouter du texte", "Text hinzufügen", "Adicionar texto", "Добавить текст", "إضافة نص"],
 "cite_guard": ["AI答案核查", "Answer Check", "AI回答チェック", "AI 답변 검증", "Verificar respuesta", "Vérifier la réponse", "Antwort prüfen", "Verificar resposta", "Проверка ответа", "التحقق من الإجابة"],
 "ai_label": ["AI内容标识", "AI Content Label", "AIコンテンツ表示", "AI 콘텐츠 표시", "Etiqueta de contenido IA", "Étiquette de contenu IA", "KI-Inhaltskennzeichnung", "Rótulo de conteúdo IA", "Маркировка ИИ-контента", "وسم محتوى الذكاء"],
 "fit_check": ["适不适合我", "Fit Check", "私に合う？", "나에게 맞을까", "¿Me conviene?", "Est-ce pour moi ?", "Passt das zu mir?", "Serve para mim?", "Подойдёт ли мне", "هل يناسبني؟"],
 "cite_guard_hint": ["粘贴AI回答；加「---来源---」附来源原文可对照数字", "Paste the AI answer; add ---sources--- plus source text to cross-check numbers", "AI回答を貼り付け。---sources--- の後に原文を付けると数字を照合できます", "AI 답변 붙여넣기. ---sources--- 뒤에 원문을 붙이면 숫자를 대조합니다", "Pega la respuesta; añade ---sources--- y el texto fuente", "Collez la réponse ; ajoutez ---sources--- et le texte source", "Antwort einfügen; mit ---sources--- und Quelltext Zahlen abgleichen", "Cole a resposta; adicione ---sources--- e o texto fonte", "Вставьте ответ; добавьте ---sources--- и текст источника", "الصق الإجابة؛ أضف ---sources--- ونص المصدر لمقارنة الأرقام"],
 "ai_label_hint": ["填写标题/模型/作者与正文，或在下方填文件路径", "Title/model/author plus text, or a file path below", "タイトル/モデル/作者と本文、または下にファイルパス", "제목/모델/작성자와 본문, 또는 아래 파일 경로", "Título/modelo/autor y texto, o ruta de archivo abajo", "Titre/modèle/auteur et texte, ou chemin de fichier ci-dessous", "Titel/Modell/Autor und Text, oder Dateipfad unten", "Título/modelo/autor e texto, ou caminho do arquivo abaixo", "Название/модель/автор и текст, или путь к файлу ниже", "العنوان/النموذج/المؤلف والنص، أو مسار ملف بالأسفل"],
 "fit_check_hint": ["例如：qwen2.5:14b 预算0；或写工具名+显存/内存/价格", "e.g. qwen2.5:14b budget 0; or tool name + VRAM/RAM/price", "例：qwen2.5:14b 予算0、またはツール名+VRAM/RAM/価格", "예: qwen2.5:14b 예산0, 또는 도구명+VRAM/RAM/가격", "Ej.: qwen2.5:14b presupuesto 0; o nombre + VRAM/RAM/precio", "Ex. : qwen2.5:14b budget 0 ; ou nom + VRAM/RAM/prix", "z. B. qwen2.5:14b Budget 0; oder Name + VRAM/RAM/Preis", "Ex.: qwen2.5:14b orçamento 0; ou nome + VRAM/RAM/preço", "Напр.: qwen2.5:14b бюджет 0; или название + VRAM/RAM/цена", "مثال: qwen2.5:14b الميزانية 0؛ أو الاسم + VRAM/RAM/السعر"],
 "all_tools": ["全部", "All", "すべて", "전체", "Todo", "Tout", "Alle", "Tudo", "Все", "الكل"],
 "ready_only": ["只看可用", "Ready only", "利用可能のみ", "사용 가능만", "Solo listos", "Prêts seulement", "Nur bereit", "Só prontos", "Только готовые", "الجاهزة فقط"],
 "recent": ["最近使用", "Recent", "最近使用", "최근 사용", "Recientes", "Récents", "Zuletzt", "Recentes", "Недавние", "الأخيرة"],
 "no_results": ["没有找到工具，换个关键词试试", "No tools found — try another keyword", "見つかりません。別のキーワードを", "도구를 찾지 못했습니다", "Sin resultados", "Aucun résultat", "Keine Treffer", "Sem resultados", "Ничего не найдено", "لا نتائج"],
 "loading": ["正在检测你的电脑…", "Checking your computer…", "パソコンを確認中…", "컴퓨터 확인 중…", "Comprobando tu equipo…", "Vérification de l'ordinateur…", "Computer wird geprüft…", "Verificando o computador…", "Проверка компьютера…", "جارٍ فحص الحاسوب…"],
 "shortcut_run": ["Ctrl+Enter 运行 · Esc 返回", "Ctrl+Enter to run · Esc to go back", "Ctrl+Enter 実行 · Esc 戻る", "Ctrl+Enter 실행 · Esc 뒤로", "Ctrl+Enter ejecutar · Esc volver", "Ctrl+Entrée lancer · Échap retour", "Strg+Enter Start · Esc zurück", "Ctrl+Enter executar · Esc voltar", "Ctrl+Enter запуск · Esc назад", "Ctrl+Enter للتشغيل · Esc للرجوع"],
 "invoice_helper": ["AI发票助手", "Invoice Helper", "AI請求書", "AI 영수증 도우미", "Facturas IA", "Factures IA", "KI-Rechnungen", "Faturas IA", "ИИ-счета", "مساعد الفواتير"],
 "contract_review": ["AI合同审查", "Contract Review", "AI契約チェック", "AI 계약 검토", "Contratos IA", "Contrats IA", "KI-Verträge", "Contratos IA", "ИИ-договоры", "مراجعة العقود"],
 "meeting_assistant": ["AI会议助手", "Meeting Assistant", "AI会議アシスタント", "AI 회의 도우미", "Reuniones IA", "Réunions IA", "KI-Meetings", "Reuniões IA", "ИИ-встречи", "مساعد الاجتماعات"],
 "resume_opt": ["AI简历优化", "Resume Optimizer", "AI履歴書最適化", "AI 이력서 최적화", "Currículum IA", "CV IA", "KI-Lebenslauf", "Currículo IA", "ИИ-резюме", "تحسين السيرة"],
 "customer_service": ["AI客服话术", "Service Scripts", "AI接客文", "AI 상담 문구", "Atención IA", "Service client IA", "KI-Service", "Atendimento IA", "ИИ-поддержка", "نصوص خدمة العملاء"],
 "topic_ideas": ["AI选题助手", "Topic Ideas", "AIテーマ提案", "AI 주제 추천", "Temas IA", "Idées de sujets IA", "KI-Themen", "Temas IA", "ИИ-темы", "أفكار مواضيع"],
 "reading_notes": ["AI读书笔记", "Reading Notes", "AI読書ノート", "AI 독서 노트", "Notas de lectura IA", "Notes de lecture IA", "KI-Lesenotizen", "Notas de leitura IA", "ИИ-заметки", "ملاحظات قراءة"],
 "bookkeeping": ["AI记账", "Bookkeeping", "AI家計簿", "AI 가계부", "Contabilidad IA", "Comptabilité IA", "KI-Buchhaltung", "Contabilidade IA", "ИИ-учёт", "مسك الدفاتر"],
 "novel_continue": ["AI小说续写", "Novel Continuation", "AI小説の続き", "AI 소설 이어쓰기", "Continuar novela IA", "Suite de roman IA", "KI-Romanfortsetzung", "Continuar romance IA", "ИИ-продолжение романа", "متابعة الرواية"],
 "murder_mystery": ["AI剧本杀", "Murder Mystery", "AIマーダーミステリー", "AI 머더 미스터리", "Misterio IA", "Meurtre mystère IA", "KI-Krimi", "Mistério IA", "ИИ-детектив", "لغز جريمة"],
 "debate_practice": ["AI辩论陪练", "Debate Practice", "AI討論練習", "AI 토론 연습", "Debate IA", "Débat IA", "KI-Debatte", "Debate IA", "ИИ-дебаты", "تدريب مناظرة"],
 "mistake_book": ["AI错题本", "Mistake Book", "AI間違いノート", "AI 오답 노트", "Errores IA", "Cahier d'erreurs IA", "KI-Fehlerbuch", "Caderno de erros IA", "ИИ-ошибки", "دفتر الأخطاء"],
 "vocab_cards": ["AI背单词", "Vocabulary Cards", "AI単語カード", "AI 단어 카드", "Vocabulario IA", "Vocabulaire IA", "KI-Vokabeln", "Vocabulário IA", "ИИ-слова", "بطاقات مفردات"],
 "invoice_helper_hint": ["粘贴发票文字（多张用---分隔），或下方填图片/文本路径", "Paste invoice text (--- between invoices) or a file path below", "請求書テキストを貼る（複数は---）", "영수증 텍스트 붙여넣기 (여러 장은 ---)", "Pega el texto de la factura (--- entre varias)", "Collez le texte de la facture (--- entre plusieurs)", "Rechnungstext einfügen (--- dazwischen)", "Cole o texto da fatura (--- entre várias)", "Вставьте текст счёта (--- между счетами)", "الصق نص الفاتورة (--- بين الفواتير)"],
 "contract_review_hint": ["粘贴合同全文，或下方填合同文件路径", "Paste the full contract or a file path below", "契約全文を貼る", "계약 전문 붙여넣기", "Pega el contrato completo", "Collez le contrat complet", "Vertrag vollständig einfügen", "Cole o contrato completo", "Вставьте договор полностью", "الصق العقد كاملًا"],
 "meeting_assistant_hint": ["粘贴会议文稿/字幕，或下方填 srt/vtt/txt 路径", "Paste transcript/subtitles or an srt/vtt/txt path below", "会議原稿/字幕を貼る", "회의 원고/자막 붙여넣기", "Pega la transcripción o subtítulos", "Collez la transcription ou les sous-titres", "Transkript/Untertitel einfügen", "Cole a transcrição ou legendas", "Вставьте стенограмму или субтитры", "الصق محضر الاجتماع أو الترجمة"],
 "resume_opt_hint": ["粘贴简历；岗位要求加在「---岗位---」之后", "Paste resume; add job post after ---岗位---", "履歴書を貼る。求人は ---岗位--- の後", "이력서 붙여넣기, 공고는 ---岗位--- 뒤", "Pega tu CV; oferta tras ---岗位---", "Collez le CV ; offre après ---岗位---", "Lebenslauf einfügen; Stelle nach ---岗位---", "Cole o currículo; vaga após ---岗位---", "Вставьте резюме; вакансия после ---岗位---", "الصق السيرة؛ الوظيفة بعد ---岗位---"],
 "customer_service_hint": ["描述客户问题，或粘贴客户原话/话术草稿", "Describe the customer issue or paste their message", "顧客の問題を書く", "고객 문제를 적기", "Describe el problema del cliente", "Décrivez le problème du client", "Kundenproblem beschreiben", "Descreva o problema do cliente", "Опишите проблему клиента", "صِف مشكلة العميل"],
 "topic_ideas_hint": ["例如：本地AI工具，面向普通上班族，短视频", "e.g. local AI tools, for office workers, short video", "例：ローカルAI、会社員向け、ショート動画", "예: 로컬 AI, 직장인 대상, 숏폼", "Ej.: IA local, oficinistas, vídeo corto", "Ex. : IA locale, salariés, vidéo courte", "z. B. lokale KI, Büro, Kurzvideo", "Ex.: IA local, escritório, vídeo curto", "Напр.: локальный ИИ, офисные, короткое видео", "مثال: ذكاء محلي، موظفون، فيديو قصير"],
 "reading_notes_hint": ["粘贴书摘/章节原文，或下方填文本路径", "Paste excerpts/chapter or a text file path below", "抜粋/章を貼る", "발췌/장 붙여넣기", "Pega extractos o un capítulo", "Collez des extraits ou un chapitre", "Auszüge/Kapitel einfügen", "Cole trechos ou capítulo", "Вставьте отрывки или главу", "الصق مقتطفات أو فصلًا"],
 "bookkeeping_hint": ["每行一笔：昨天午饭35 / 工资8000", "One per line: lunch 35 / salary 8000", "1行1件：昼食35 / 給料8000", "한 줄씩: 점심 35 / 월급 8000", "Una por línea: comida 35 / salario 8000", "Une par ligne : repas 35 / salaire 8000", "Pro Zeile: Mittagessen 35 / Gehalt 8000", "Uma por linha: almoço 35 / salário 8000", "По одной в строке: обед 35 / зарплата 8000", "سطر لكل عملية: غداء 35 / راتب 8000"],
 "novel_continue_hint": ["粘贴小说前文；方向加在「---方向---」之后", "Paste story so far; direction after ---方向---", "前文を貼る。方向は ---方向--- の後", "앞부분 붙여넣기, 방향은 ---方向--- 뒤", "Pega la historia; dirección tras ---方向---", "Collez l'histoire ; direction après ---方向---", "Geschichte einfügen; Richtung nach ---方向---", "Cole a história; direção após ---方向---", "Вставьте текст; направление после ---方向---", "الصق القصة؛ الاتجاه بعد ---方向---"],
 "murder_mystery_hint": ["例如：民国宅邸，6人", "e.g. old mansion, 6 players", "例：古い屋敷、6人", "예: 오래된 저택, 6명", "Ej.: mansión antigua, 6 jugadores", "Ex. : vieux manoir, 6 joueurs", "z. B. altes Herrenhaus, 6 Spieler", "Ex.: mansão antiga, 6 jogadores", "Напр.: старый особняк, 6 игроков", "مثال: قصر قديم، 6 لاعبين"],
 "debate_practice_hint": ["填写辩题；论点加在「---我的论点---」之后", "Topic; your argument after ---我的论点---", "論題を書く。主張は ---我的论点--- の後", "주제 입력, 주장은 ---我的论点--- 뒤", "Tema; tu argumento tras ---我的论点---", "Sujet ; argument après ---我的论点---", "Thema; Argument nach ---我的论点---", "Tema; argumento após ---我的论点---", "Тема; аргумент после ---我的论点---", "الموضوع؛ حجتك بعد ---我的论点---"],
 "mistake_book_hint": ["每道错题一段：题目/我的答案/正确答案/知识点", "One mistake per block: question/my answer/correct/topic", "1問1段：問題/自分の答え/正解/単元", "문제마다 한 단락: 문제/내 답/정답/단원", "Un error por bloque: pregunta/mi respuesta/correcta/tema", "Une erreur par bloc : question/ma réponse/correcte/thème", "Ein Fehler pro Block: Frage/meine Antwort/richtig/Thema", "Um erro por bloco: pergunta/minha resposta/correta/tema", "Одна ошибка в блоке: вопрос/мой ответ/верный/тема", "خطأ في كل فقرة: السؤال/إجابتي/الصحيحة/الموضوع"],
 "vocab_cards_hint": ["每行一个单词，可带释义：abandon 放弃", "One word per line, meaning optional: abandon 放弃", "1行1単語：abandon 放弃", "한 줄 한 단어: abandon 放弃", "Una palabra por línea: abandon 放弃", "Un mot par ligne : abandon 放弃", "Ein Wort pro Zeile: abandon 放弃", "Uma palavra por linha: abandon 放弃", "Одно слово в строке: abandon 放弃", "كلمة في كل سطر: abandon 放弃"],
 "writing_group": ["AI写作工坊", "AI Writing Studio", "AI Writing Studio", "AI Writing Studio", "AI Writing Studio", "AI Writing Studio", "AI Writing Studio", "AI Writing Studio", "AI Writing Studio", "AI Writing Studio"],
 "learning_group": ["AI学习助手", "AI Learning Assistant", "AI Learning Assistant", "AI Learning Assistant", "AI Learning Assistant", "AI Learning Assistant", "AI Learning Assistant", "AI Learning Assistant", "AI Learning Assistant", "AI Learning Assistant"],
 "tech_group": ["AI科技前沿助手", "AI Frontier Assistant", "AI Frontier Assistant", "AI Frontier Assistant", "AI Frontier Assistant", "AI Frontier Assistant", "AI Frontier Assistant", "AI Frontier Assistant", "AI Frontier Assistant", "AI Frontier Assistant"],
 "patent_search": ["AI专利检索助手", "Patent Search Assistant", "Patent Search Assistant", "Patent Search Assistant", "Patent Search Assistant", "Patent Search Assistant", "Patent Search Assistant", "Patent Search Assistant", "Patent Search Assistant", "Patent Search Assistant"],
 "paper_assistant": ["AI论文助手", "Paper Assistant", "Paper Assistant", "Paper Assistant", "Paper Assistant", "Paper Assistant", "Paper Assistant", "Paper Assistant", "Paper Assistant", "Paper Assistant"],
 "experiment_design": ["AI实验设计助手", "Experiment Design Assistant", "Experiment Design Assistant", "Experiment Design Assistant", "Experiment Design Assistant", "Experiment Design Assistant", "Experiment Design Assistant", "Experiment Design Assistant", "Experiment Design Assistant", "Experiment Design Assistant"],
 "model3d": ["AI 3D建模助手", "3D Modeling Assistant", "3D Modeling Assistant", "3D Modeling Assistant", "3D Modeling Assistant", "3D Modeling Assistant", "3D Modeling Assistant", "3D Modeling Assistant", "3D Modeling Assistant", "3D Modeling Assistant"],
 "robot_code": ["AI机器人编程助手", "Robot Coding Assistant", "Robot Coding Assistant", "Robot Coding Assistant", "Robot Coding Assistant", "Robot Coding Assistant", "Robot Coding Assistant", "Robot Coding Assistant", "Robot Coding Assistant", "Robot Coding Assistant"],
 "chip_design": ["AI芯片设计助手", "Chip Design Assistant", "Chip Design Assistant", "Chip Design Assistant", "Chip Design Assistant", "Chip Design Assistant", "Chip Design Assistant", "Chip Design Assistant", "Chip Design Assistant", "Chip Design Assistant"],
 "quantum": ["AI量子计算助手", "Quantum Computing Assistant", "Quantum Computing Assistant", "Quantum Computing Assistant", "Quantum Computing Assistant", "Quantum Computing Assistant", "Quantum Computing Assistant", "Quantum Computing Assistant", "Quantum Computing Assistant", "Quantum Computing Assistant"],
 "bci": ["AI脑机接口助手", "BCI Assistant", "BCI Assistant", "BCI Assistant", "BCI Assistant", "BCI Assistant", "BCI Assistant", "BCI Assistant", "BCI Assistant", "BCI Assistant"],
 "autonomous_driving": ["AI自动驾驶助手", "Autonomous Driving Assistant", "Autonomous Driving Assistant", "Autonomous Driving Assistant", "Autonomous Driving Assistant", "Autonomous Driving Assistant", "Autonomous Driving Assistant", "Autonomous Driving Assistant", "Autonomous Driving Assistant", "Autonomous Driving Assistant"],
 "new_materials": ["AI新材料助手", "New Materials Assistant", "New Materials Assistant", "New Materials Assistant", "New Materials Assistant", "New Materials Assistant", "New Materials Assistant", "New Materials Assistant", "New Materials Assistant", "New Materials Assistant"],
 "writing_group_hint": ["先选上方子工具，再输入需求", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type"],
 "learning_group_hint": ["先选上方子工具，再输入内容", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type", "Pick a sub-tool above, then type"],
 "tech_group_hint": ["先选上方子工具，再描述需求（助手类）", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)", "Pick a sub-tool above (assistant tools)"],
 "patent_search_hint": ["描述发明点：解决什么问题、怎么做", "Describe the invention and problem solved", "Describe the invention and problem solved", "Describe the invention and problem solved", "Describe the invention and problem solved", "Describe the invention and problem solved", "Describe the invention and problem solved", "Describe the invention and problem solved", "Describe the invention and problem solved", "Describe the invention and problem solved"],
 "paper_assistant_hint": ["粘贴论文草稿/提纲，或填文本路径", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path", "Paste paper draft/outline or a file path"],
 "experiment_design_hint": ["例如：比较两种肥料对小麦产量的影响", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield", "e.g. compare two fertilizers on wheat yield"],
 "model3d_hint": ["例如：长80宽50高30的盒子，顶部圆柱凸起，中间打孔", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole", "e.g. box 80x50x30, cylinder boss, center hole"],
 "robot_code_hint": ["例如：Arduino小车，超声波避障，两个直流电机", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors", "e.g. Arduino car, ultrasonic avoidance, 2 motors"],
 "chip_design_hint": ["例如：8位加法器，带进位，时钟100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz", "e.g. 8-bit adder with carry, 100MHz"],
 "quantum_hint": ["例如：2量子比特贝尔态 / Grover搜索", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search", "e.g. 2-qubit Bell state / Grover search"],
 "bci_hint": ["例如：EEG专注度控制小车，8通道", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels", "e.g. EEG focus control, 8 channels"],
 "autonomous_driving_hint": ["例如：园区低速无人车，激光雷达+摄像头，时速20公里", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h", "e.g. campus low-speed vehicle, lidar+camera, 20km/h"],
 "new_materials_hint": ["例如：轻质高强合金，含铝镁，耐腐蚀", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant", "e.g. light strong alloy with Al/Mg, corrosion resistant"],
 "copied": ["已复制", "Copied", "コピーしました", "복사됨", "Copiado", "Copié", "Kopiert", "Copiado", "Скопировано", "تم النسخ"],
}

UI = {lang: {k: v[i] for k, v in _ROWS.items()} for i, lang in enumerate(LANGS)}


def ui(lang=DEFAULT_LANG):
    return UI[normalize_lang(lang)]

# 应用名（与 LANGS 同序：zh-CN, en, ja, ko, es, fr, de, pt, ru, ar）
APP_NAMES = ("本地AI工具箱", "Local AI Studio", "ローカルAIツール箱", "로컬 AI 도구함", "Estudio de IA local", "Studio IA local", "Lokales KI-Studio", "Estúdio de IA local", "Локальная ИИ-студия", "استوديو الذكاء الاصطناعي المحلي")


def app_name(lang=None):
    """应用名随语言切换；未知语言回退中文名。"""
    if lang:
        key = str(lang).strip().lower().replace("_", "-")
        for code, name in zip(LANGS, APP_NAMES):
            if key == code.lower() or key.startswith(code.lower() + "-"):
                return name
        if key.startswith("zh"):
            return APP_NAMES[0]
    return APP_NAMES[0]
