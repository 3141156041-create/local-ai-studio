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
 "app_name": ["本地AI工具箱", "Local AI Studio", "ローカルAIスタジオ", "로컬 AI 스튜디오", "Estudio IA Local", "Studio IA Local", "Lokales KI-Studio", "Estúdio IA Local", "Локальная ИИ-студия", "استوديو الذكاء المحلي"],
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
 "copied": ["已复制", "Copied", "コピーしました", "복사됨", "Copiado", "Copié", "Kopiert", "Copiado", "Скопировано", "تم النسخ"],
}

UI = {lang: {k: v[i] for k, v in _ROWS.items()} for i, lang in enumerate(LANGS)}


def ui(lang=DEFAULT_LANG):
    return UI[normalize_lang(lang)]
