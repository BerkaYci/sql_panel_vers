"""
Uygulama Ayarları ve Sabitler
"""

# Uygulama Bilgileri
APP_NAME = "SQL Panel - Veritabanı Yönetim Sistemi"
APP_VERSION = "2.0.0"
APP_AUTHOR = "Berkay AVCI"

# Pencere Ayarları
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900
WINDOW_TITLE = f"{APP_NAME} v{APP_VERSION}"

# Renk Paleti - KOYU TEMA (Göz dostu)
COLORS = {
    # Ana Renkler
    'primary': '#4A9FD4',  # Mavi
    'success': '#4CAF50',  # Yeşil
    'danger': '#F44336',  # Kırmızı
    'warning': '#FF9800',  # Turuncu
    'info': '#9C27B0',  # Mor
    'dark': '#1E1E1E',  # Koyu
    'light': '#3C3C3C',  # Açık koyu

    # Arka Plan Renkleri (Koyu Tema)
    'bg_dark': '#1E1E1E',      # Ana koyu arka plan
    'bg_medium': '#252526',    # Orta koyu
    'bg_light': '#2D2D30',     # Panel arka planı
    'bg_white': '#333333',     # Beyaz yerine koyu gri
    'bg_card': '#3C3C3C',      # Kart arka planı

    # Metin Renkleri
    'text_white': '#FFFFFF',
    'text_dark': '#E0E0E0',
    'text_gray': '#808080',
    'text_light': '#D4D4D4',
    'text_muted': '#6E6E6E',

    # Durum Renkleri
    'status_active': '#4CAF50',
    'status_inactive': '#6E6E6E',
    'status_error': '#F44336',

    # Treeview Renkleri (Koyu Tema)
    'tree_even': '#2D2D30',
    'tree_odd': '#333333',
    'tree_changed': '#4A4000',
    'tree_new': '#004040',
    'tree_deleted': '#400000',
    
    # Kenarlık Renkleri
    'border': '#3C3C3C',
    'border_light': '#4A4A4A',
}

# Font Ayarları
FONTS = {
    'title': ('Arial', 14, 'bold'),
    'subtitle': ('Arial', 12, 'bold'),
    'normal': ('Arial', 10),
    'small': ('Arial', 9),
    'code': ('Consolas', 11),
    'footer': ('Arial', 9, 'italic'),
}

# Veritabanı Ayarları
DB_SETTINGS = {
    'timeout': 10,  # Bağlantı timeout (saniye)
    'check_same_thread': False,  # Thread kontrolü
    'isolation_level': None,  # Otomatik commit
}

# Treeview Ayarları
TREEVIEW_SETTINGS = {
    'row_height': 25,
    'column_width': 120,
    'show_lines': True,
}

# Veri Önizleme Limitleri
DATA_LIMITS = {
    'preview_rows': 50,  # Tablo önizlemesinde gösterilecek satır
    'large_table_threshold': 1000,  # Büyük tablo uyarı limiti
    'max_export_rows': 100000,  # Excel export limiti
    'auto_limit': 10000,  # SELECT sorgularına otomatik eklenen LIMIT
}

# Kullanıcı Deneyimi Ayarları
UX_SETTINGS = {
    'show_success_popup': False,  # Başarılı sorgu popup'ı göster
    'show_optimization_popup': False,  # Optimizasyon popup'ı göster
    'auto_optimize_queries': True,  # Sorguları otomatik optimize et
    'silent_mode': True,  # Sessiz mod - minimum popup
}

# SQL Editör Ayarları
EDITOR_SETTINGS = {
    'theme': 'dark',  # 'dark' veya 'light'
    'font_family': 'Consolas',
    'font_size': 11,
    'tab_size': 4,
    'show_line_numbers': False,  # Gelecek özellik
    'auto_complete': False,  # Gelecek özellik
}

# Syntax Highlighting Renkleri (Dark Tema)
HIGHLIGHT_COLORS_DARK = {
    'keyword': '#569CD6',      # Mavi - SELECT, FROM, WHERE
    'function': '#DCDCAA',     # Sarı - COUNT, SUM, ROUND
    'string': '#CE9178',       # Turuncu - 'text'
    'number': '#B5CEA8',       # Yeşil - 123, 45.67
    'comment': '#6A9955',      # Koyu yeşil - -- yorum
    'datatype': '#4EC9B0',     # Cyan - INTEGER, TEXT
    'operator': '#D4D4D4',     # Gri - =, <, >
    'bracket': '#FFD700',      # Altın - (, )
}

# Syntax Highlighting Renkleri (Light Tema)
HIGHLIGHT_COLORS_LIGHT = {
    'keyword': '#0000FF',      # Mavi
    'function': '#795E26',     # Kahverengi
    'string': '#A31515',       # Kırmızı
    'number': '#098658',       # Yeşil
    'comment': '#008000',      # Yeşil
    'datatype': '#267F99',     # Cyan
    'operator': '#000000',     # Siyah
    'bracket': '#0431FA',      # Koyu mavi
}

# Dosya Ayarları
FILE_TYPES = {
    'db': [("SQLite Database", "*.db"), ("All Files", "*.*")],
    'csv': [("CSV Files", "*.csv"), ("Text Files", "*.txt"), ("All Files", "*.*")],
    'excel': [("Excel Files", "*.xlsx *.xls"), ("All Files", "*.*")],
    'sql': [("SQL Files", "*.sql"), ("Text Files", "*.txt"), ("All Files", "*.*")],
}

# Hızlı Sorgular
QUICK_QUERIES = [
    ("📋 Tüm Veritabanları", "PRAGMA database_list;"),
    ("🗂️ Ana DB Tabloları", "SELECT name FROM sqlite_master WHERE type='table';"),
    ("🔗 Attached DB Tabloları", "SELECT name FROM attached_db.sqlite_master WHERE type='table';"),
    ("📊 Tablo Sayısı", "SELECT COUNT(*) as tablo_sayisi FROM sqlite_master WHERE type='table';"),
    ("🔍 Tablo Yapısı", "PRAGMA table_info(tablo_adi);"),
    ("🔢 Kayıt Sayısı", "SELECT COUNT(*) FROM tablo_adi;"),
    ("📅 Son Değişiklik", "SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name;"),
]

# Mesajlar
MESSAGES = {
    'no_db': "⚠️ Önce bir veritabanı açın!",
    'no_table': "⚠️ Önce bir tablo seçin!",
    'no_data': "⚠️ Gösterilecek veri yok!",
    'success': "✅ İşlem başarılı!",
    'error': "❌ Bir hata oluştu!",
    'confirm_delete': "❓ Silmek istediğinizden emin misiniz?",
    'confirm_close': "❓ Uygulamayı kapatmak istiyor musunuz?",
}

# İkonlar (Emoji)
ICONS = {
    'database': '🗄️',
    'table': '📋',
    'query': '🔍',
    'edit': '✏️',
    'add': '➕',
    'delete': '🗑️',
    'save': '💾',
    'export': '📤',
    'import': '📥',
    'refresh': '🔄',
    'success': '✅',
    'error': '❌',
    'warning': '⚠️',
    'info': 'ℹ️',
    'connect': '🔗',
    'disconnect': '❌',
}