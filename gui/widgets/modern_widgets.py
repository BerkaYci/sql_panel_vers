"""
Modern Widgets - Profesyonel Tkinter Bileşenleri
Hover efektli butonlar, gradient butonlar, status badge'ler
"""

import tkinter as tk
from tkinter import ttk
from config.settings import COLORS, FONTS


class ModernButton(tk.Button):
    """Hover efektli modern buton"""
    
    def __init__(self, parent, text, command, bg_color, fg_color=None,
                 font=None, hover_color=None, active_color=None, **kwargs):
        
        fg_color = fg_color or COLORS['text_white']
        font = font or FONTS['normal']
        
        super().__init__(parent, text=text, command=command,
                        bg=bg_color, fg=fg_color, font=font,
                        relief="flat", borderwidth=0, cursor="hand2",
                        activebackground=active_color if active_color else bg_color,
                        activeforeground=fg_color, **kwargs)
        
        self.original_bg = bg_color
        self.hover_color = hover_color if hover_color else self._lighten_color(bg_color, 20)
        self.active_color = active_color if active_color else self._darken_color(bg_color, 10)
        
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)
    
    def _on_enter(self, event):
        self.config(bg=self.hover_color)
    
    def _on_leave(self, event):
        self.config(bg=self.original_bg)
    
    def _on_press(self, event):
        self.config(bg=self.active_color)
    
    def _on_release(self, event):
        self.config(bg=self.hover_color)
    
    def _lighten_color(self, hex_color, percent):
        """Rengi açar"""
        hex_color = hex_color.lstrip('#')
        rgb = list(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        rgb = [min(255, int(c + (255 - c) * percent / 100)) for c in rgb]
        return f"#{''.join(f'{c:02x}' for c in rgb)}"
    
    def _darken_color(self, hex_color, percent):
        """Rengi koyulaştırır"""
        hex_color = hex_color.lstrip('#')
        rgb = list(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        rgb = [max(0, int(c * (1 - percent / 100))) for c in rgb]
        return f"#{''.join(f'{c:02x}' for c in rgb)}"


class GradientButton(tk.Canvas):
    """Gradient arka planlı buton"""
    
    def __init__(self, parent, text, command, color1, color2, 
                 width=120, height=35, font=None, **kwargs):
        super().__init__(parent, width=width, height=height, 
                        highlightthickness=0, **kwargs)
        
        self.command = command
        self.text = text
        self.color1 = color1
        self.color2 = color2
        self.font = font or FONTS['normal']
        
        self._draw_gradient()
        self._draw_text()
        
        self.bind("<Button-1>", self._on_click)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
    
    def _draw_gradient(self):
        """Gradient çiz"""
        width = self.winfo_reqwidth()
        height = self.winfo_reqheight()
        
        r1, g1, b1 = self._hex_to_rgb(self.color1)
        r2, g2, b2 = self._hex_to_rgb(self.color2)
        
        for i in range(height):
            ratio = i / height
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            color = f'#{r:02x}{g:02x}{b:02x}'
            self.create_line(0, i, width, i, fill=color)
    
    def _draw_text(self):
        """Metin çiz"""
        width = self.winfo_reqwidth()
        height = self.winfo_reqheight()
        self.create_text(width//2, height//2, text=self.text,
                        fill=COLORS['text_white'], font=self.font)
    
    def _hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def _on_click(self, event):
        if self.command:
            self.command()
    
    def _on_enter(self, event):
        self.config(cursor="hand2")
    
    def _on_leave(self, event):
        self.config(cursor="")


class IconButton(tk.Button):
    """Sadece ikon içeren buton"""
    
    def __init__(self, parent, icon, command, bg_color=None, size=24, **kwargs):
        bg_color = bg_color or COLORS['bg_medium']
        
        super().__init__(parent, text=icon, command=command,
                        bg=bg_color, fg=COLORS['text_white'],
                        font=('Segoe UI Emoji', size // 2),
                        relief="flat", borderwidth=0, cursor="hand2",
                        width=2, height=1, **kwargs)
        
        self.original_bg = bg_color
        self.bind("<Enter>", lambda e: self.config(bg=COLORS['bg_light']))
        self.bind("<Leave>", lambda e: self.config(bg=self.original_bg))


class StatusBadge(tk.Label):
    """Durum rozeti"""
    
    STATUS_COLORS = {
        'success': COLORS['success'],
        'warning': COLORS['warning'],
        'danger': COLORS['danger'],
        'info': COLORS['info'],
        'primary': COLORS['primary'],
    }
    
    def __init__(self, parent, text, status='info', **kwargs):
        color = self.STATUS_COLORS.get(status, COLORS['info'])
        
        super().__init__(parent, text=text,
                        bg=color, fg=COLORS['text_white'],
                        font=FONTS['small'],
                        padx=8, pady=2, **kwargs)
    
    def set_status(self, text, status='info'):
        """Durumu güncelle"""
        color = self.STATUS_COLORS.get(status, COLORS['info'])
        self.config(text=text, bg=color)


class ToggleSwitch(tk.Canvas):
    """Toggle switch widget"""
    
    def __init__(self, parent, command=None, initial=False, **kwargs):
        super().__init__(parent, width=50, height=25, 
                        highlightthickness=0, bg=COLORS['bg_medium'], **kwargs)
        
        self.command = command
        self.is_on = initial
        
        self._draw()
        self.bind("<Button-1>", self._toggle)
    
    def _draw(self):
        """Switch'i çiz"""
        self.delete("all")
        
        # Arka plan
        bg_color = COLORS['success'] if self.is_on else COLORS['bg_light']
        self.create_rounded_rect(2, 2, 48, 23, radius=10, fill=bg_color)
        
        # Düğme
        x = 30 if self.is_on else 15
        self.create_oval(x-8, 5, x+8, 20, fill=COLORS['text_white'], outline='')
    
    def create_rounded_rect(self, x1, y1, x2, y2, radius=10, **kwargs):
        """Yuvarlak köşeli dikdörtgen"""
        points = [
            x1+radius, y1,
            x2-radius, y1,
            x2, y1,
            x2, y1+radius,
            x2, y2-radius,
            x2, y2,
            x2-radius, y2,
            x1+radius, y2,
            x1, y2,
            x1, y2-radius,
            x1, y1+radius,
            x1, y1
        ]
        return self.create_polygon(points, smooth=True, **kwargs)
    
    def _toggle(self, event):
        self.is_on = not self.is_on
        self._draw()
        if self.command:
            self.command(self.is_on)
    
    def get(self):
        return self.is_on
    
    def set(self, value):
        self.is_on = value
        self._draw()


def create_styled_button(parent, text, command, style='primary', icon=None, **kwargs):
    """Stil bazlı buton oluştur"""
    
    STYLES = {
        'primary': COLORS['primary'],
        'success': COLORS['success'],
        'danger': COLORS['danger'],
        'warning': COLORS['warning'],
        'info': COLORS['info'],
        'dark': COLORS['dark'],
    }
    
    bg_color = STYLES.get(style, COLORS['primary'])
    display_text = f"{icon} {text}" if icon else text
    
    return ModernButton(parent, display_text, command, bg_color, **kwargs)

