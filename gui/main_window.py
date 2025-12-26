"""
Ana Pencere Modülü
Uygulamanın ana GUI yapısı
"""

import tkinter as tk
from tkinter import ttk, messagebox
import os

# Config
from config.settings import *

# Core
from core.database_manager import DatabaseManager
from core.query_executor import QueryExecutor
from core.saved_queries_manager import SavedQueriesManager

# GUI Tabs
from gui.tabs.query_tab import QueryTab
from gui.tabs.databases_tab import DatabasesTab
from gui.tabs.tables_tab import TablesTab
from gui.tabs.editor_tab import EditorTab
from gui.tabs.my_queries_tab import MyQueriesTab

# GUI Widgets
from gui.widgets.toolbar import Toolbar


class MainWindow:
    """Ana uygulama penceresi"""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title(WINDOW_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        # Maximize window
        if os.name == 'nt':  # Windows
            self.root.state('zoomed')

        # Core components
        self.db_manager = DatabaseManager()
        self.query_executor = QueryExecutor(self.db_manager)
        self.saved_queries = SavedQueriesManager()

        # Style configuration
        self.setup_style()

        # GUI setup
        self.setup_gui()

        # Pencere kapatma eventi
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def setup_style(self):
        """Tkinter style ayarları - Koyu Tema"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Ana pencere arka planı
        self.root.configure(bg=COLORS['bg_dark'])

        # Treeview style (Koyu tema)
        style.configure("Treeview",
                       background=COLORS['bg_light'],
                       foreground=COLORS['text_light'],
                       fieldbackground=COLORS['bg_light'],
                       font=FONTS['normal'],
                       borderwidth=0)
        
        style.map("Treeview",
                 background=[('selected', COLORS['primary'])],
                 foreground=[('selected', COLORS['text_white'])])

        style.configure("Treeview.Heading",
                       background=COLORS['bg_medium'],
                       foreground=COLORS['text_white'],
                       font=FONTS['subtitle'],
                       borderwidth=0)
        
        style.map("Treeview.Heading",
                 background=[('active', COLORS['primary'])])

        # Combobox style (Koyu tema)
        style.configure("TCombobox",
                       fieldbackground=COLORS['bg_light'],
                       background=COLORS['bg_medium'],
                       foreground=COLORS['text_light'],
                       arrowcolor=COLORS['text_light'])
        
        style.map("TCombobox",
                 fieldbackground=[('readonly', COLORS['bg_light'])],
                 selectbackground=[('readonly', COLORS['primary'])])
        
        # Frame style
        style.configure("TFrame", background=COLORS['bg_dark'])
        
        # Notebook (Tab) style
        style.configure("TNotebook", 
                       background=COLORS['bg_dark'],
                       borderwidth=0)
        style.configure("TNotebook.Tab",
                       background=COLORS['bg_medium'],
                       foreground=COLORS['text_light'],
                       padding=[12, 6],
                       font=FONTS['normal'])
        style.map("TNotebook.Tab",
                 background=[('selected', COLORS['bg_light']), ('active', COLORS['bg_light'])],
                 foreground=[('selected', COLORS['text_white'])])
        
        # Scrollbar style
        style.configure("Vertical.TScrollbar",
                       background=COLORS['bg_medium'],
                       troughcolor=COLORS['bg_dark'],
                       borderwidth=0,
                       arrowcolor=COLORS['text_gray'])
        
        style.configure("Horizontal.TScrollbar",
                       background=COLORS['bg_medium'],
                       troughcolor=COLORS['bg_dark'],
                       borderwidth=0,
                       arrowcolor=COLORS['text_gray'])

    def setup_gui(self):
        """GUI bileşenlerini oluştur"""
        # Ana frame (koyu arka plan)
        main_frame = tk.Frame(self.root, bg=COLORS['bg_dark'])
        main_frame.pack(fill="both", expand=True)
        
        # Toolbar
        self.toolbar = Toolbar(main_frame, self)
        self.toolbar.frame.pack(fill="x")

        # Notebook (tabs)
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill="both", expand=True, padx=5, pady=5)

        # Create tabs
        self.query_tab = QueryTab(self.notebook, self)
        self.my_queries_tab = MyQueriesTab(self.notebook, self)
        self.databases_tab = DatabasesTab(self.notebook, self)
        self.tables_tab = TablesTab(self.notebook, self)
        self.editor_tab = EditorTab(self.notebook, self)

        # Add tabs to notebook
        self.notebook.add(self.query_tab.frame, text=f"{ICONS['query']} SQL Sorguları")
        self.notebook.add(self.my_queries_tab.frame, text="💾 Sorgularım")
        self.notebook.add(self.databases_tab.frame, text=f"{ICONS['database']} Veritabanları")
        self.notebook.add(self.tables_tab.frame, text=f"{ICONS['table']} Tablolar")
        self.notebook.add(self.editor_tab.frame, text=f"{ICONS['edit']} Veri Düzenleme")

        # Footer
        self.setup_footer()

    def setup_footer(self):
        """Alt bilgi çubuğu"""
        footer_frame = tk.Frame(self.root, bg=COLORS['bg_dark'], height=30)
        footer_frame.pack(side="bottom", fill="x")
        footer_frame.pack_propagate(False)

        # Version
        version_label = tk.Label(
            footer_frame,
            text=f"Version {APP_VERSION}",
            bg=COLORS['bg_dark'],
            fg=COLORS['text_gray'],
            font=FONTS['small']
        )
        version_label.pack(side="left", padx=10, pady=5)

        # Author
        author_label = tk.Label(
            footer_frame,
            text=f"Developed by {APP_AUTHOR}",
            bg=COLORS['bg_dark'],
            fg=COLORS['text_white'],
            font=FONTS['footer']
        )
        author_label.pack(side="right", padx=10, pady=5)

        # Status
        self.status_label = tk.Label(
            footer_frame,
            text=f"{ICONS['info']} Hazır",
            bg=COLORS['bg_dark'],
            fg=COLORS['text_light'],
            font=FONTS['normal']
        )
        self.status_label.pack(side="left", padx=20, pady=5)

    def update_status(self, message: str, color: str = None):
        """Durum mesajını güncelle"""
        if color:
            self.status_label.config(text=message, fg=color)
        else:
            self.status_label.config(text=message)

        self.root.update_idletasks()

    def refresh_all(self):
        """Tüm sekmeleri yenile"""
        self.toolbar.update_info()
        self.databases_tab.refresh()
        self.tables_tab.refresh()
        self.editor_tab.refresh()
        self.query_tab.update_db_combo()

    def on_closing(self):
        """Pencere kapatılırken"""
        if messagebox.askokcancel("Çıkış", MESSAGES['confirm_close']):
            # Tüm bağlantıları kapat
            count = self.db_manager.close_all()
            if count > 0:
                self.update_status(f"{ICONS['success']} {count} bağlantı kapatıldı",
                                 COLORS['success'])

            self.root.destroy()

    def run(self):
        """Uygulamayı başlat"""
        self.root.mainloop()