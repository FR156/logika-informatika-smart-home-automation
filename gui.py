"""GUI desktop (Tkinter/ttk) untuk simulasi Smart Home Automation.

Peran file ini: lapisan presentasi + interaksi di atas simulasi yang SUDAH ADA.
Tidak ada logika Boolean, kebijakan energi, atau aturan keamanan yang
diimplementasikan ulang di sini -- semua keputusan tetap dijalankan oleh
modul asli (security.py, lighting.py, energy_manager.py, sensors.py,
appliances.py, boolean_operations.py) lewat kelas SmartHome di main.py.

Jalankan dengan:  python gui.py
CLI tetap berjalan seperti biasa: python main.py
"""

import tkinter as tk
from collections import deque
from datetime import datetime
from tkinter import font as tkfont, messagebox, ttk
from typing import Any, Callable, Dict, List, Optional, Tuple

import energy_manager as em
from appliances import Appliance
from boolean_operations import (OPERATOR_NAMES, evaluate_operator, operator_arity,
                                truth_table)
from config import (CATEGORY_CONDITIONAL, CATEGORY_ESSENTIAL, CATEGORY_NON_ESSENTIAL,
                    default_config, load_config)
from energy_manager import (nonessential_allowed, request_turn_on, total_energy_kwh,
                            usage_flags)
from lighting import LightingMode, evaluate_lighting
from main import SmartHome
from security import evaluate_security
from sensors import diagnostics_incomplete, door_mismatch, no_activity

# ---------------------------------------------------------------------------
# Tema visual (dark-first, aksen cyan, hijau/amber/merah untuk status)
# ---------------------------------------------------------------------------
BG = "#0b1420"
PANEL = "#131e2a"
PANEL_ALT = "#182534"
BORDER = "#243546"
BORDER_SOFT = "#1c2b3a"
TEXT = "#e8f0f8"
MUTED = "#93a7bd"
DIM = "#7c90a6"  # 5.1:1 pada PANEL -> lolos WCAG AA untuk teks normal
ACCENT = "#38bdf8"
ACCENT_SOFT = "#0e3a4d"
OK = "#34d399"
OK_SOFT = "#123a2e"
WARN = "#fbbf24"
WARN_SOFT = "#3a2f11"
DANGER = "#f87171"
DANGER_SOFT = "#3f1f1f"
NEUTRAL_SOFT = "#1d2b3b"

FONTS: Dict[str, Tuple] = {}

PAGES: List[Tuple[str, str]] = [
    ("dashboard", "Dashboard"),
    ("settings", "Pengaturan"),
    ("logic", "Logika & Demonstrasi"),
]

SENSOR_ROWS: List[Tuple[str, str, str, str]] = [
    # (field, label, teks saat True, teks saat False)
    ("door_open", "Sensor pintu utama", "TERBUKA", "TERTUTUP"),
    ("door_open_redundant", "Sensor pintu redundan", "TERBUKA", "TERTUTUP"),
    ("motion_detected", "Sensor gerak", "TERDETEKSI", "TIDAK TERDETEKSI"),
    ("motion_sensor_online", "Sensor gerak online", "ONLINE", "OFFLINE"),
    ("occupied", "Ruangan ditempati", "DITEMPATI", "KOSONG"),
    ("dark", "Ruangan gelap", "GELAP", "TERANG"),
]

OPERATOR_INFO: Dict[str, str] = {
    "AND": "AND bernilai TRUE hanya jika SEMUA masukan TRUE. "
           "Dipakai sistem untuk alarm (mode_keamanan AND aktivitas) "
           "dan lampu otomatis (occupied AND dark).",
    "OR": "OR bernilai TRUE jika MINIMAL SATU masukan TRUE. "
          "Dipakai untuk mendeteksi aktivitas: pintu terbuka OR gerakan.",
    "NOT": "NOT membalik satu nilai masukan. "
           "Dipakai kebijakan hemat energi: NOT energy_saving_mode.",
    "XOR": "XOR bernilai TRUE jika kedua masukan BERBEDA. "
           "Dipakai HANYA sebagai diagnostik: membandingkan sensor pintu utama "
           "dengan sensor pintu redundan. Bukan keputusan aktuator.",
    "NAND": "NAND adalah kebalikan AND (FALSE hanya jika semua TRUE). "
            "Dipakai HANYA sebagai diagnostik kelengkapan sensor.",
    "NOR": "NOR adalah kebalikan OR (TRUE hanya jika semua FALSE). "
           "Dipakai HANYA sebagai diagnostik: 'tidak ada aktivitas sama sekali'.",
}


def init_fonts(root: tk.Misc) -> None:
    """Memilih font yang tersedia di sistem, lalu menyiapkan ukuran tiap peran."""
    families = set(tkfont.families(root))
    sans = next((f for f in ("Inter", "Segoe UI", "Ubuntu", "Noto Sans",
                             "DejaVu Sans", "Helvetica") if f in families), "TkDefaultFont")
    mono = next((f for f in ("JetBrains Mono", "Fira Code", "DejaVu Sans Mono",
                             "Ubuntu Mono", "Courier New") if f in families), "TkFixedFont")
    # Ukuran font NEGATIF = piksel, bukan poin. Ini penting: pada display HiDPI
    # tk scaling bisa 2.6+, sehingga ukuran poin membesar 2-3x dan layout pecah.
    FONTS.update({
        "title": (sans, -23, "bold"),
        "h2": (sans, -14, "bold"),
        "body": (sans, -13),
        "body_bold": (sans, -13, "bold"),
        "small": (sans, -11),
        "caption": (sans, -10, "bold"),
        "pill": (sans, -10, "bold"),
        "value": (sans, -24, "bold"),
        "mono": (mono, -11),
        "mono_big": (mono, -17, "bold"),
        "nav": (sans, -14, "bold"),
    })


def setup_styles(root: tk.Misc) -> None:
    """Menyiapkan tema ttk 'clam' dengan warna gelap yang konsisten."""
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure(".", background=BG, foreground=TEXT, font=FONTS["body"])
    style.configure("TFrame", background=BG)
    style.configure("TLabel", background=BG, foreground=TEXT, font=FONTS["body"])
    style.configure("Card.TFrame", background=PANEL)
    style.configure("TButton", background=PANEL_ALT, foreground=TEXT, borderwidth=0,
                    focusthickness=0, padding=(12, 7), font=FONTS["body_bold"])
    style.map("TButton",
              background=[("pressed", ACCENT_SOFT), ("active", "#223449")],
              foreground=[("disabled", DIM)])
    style.configure("Accent.TButton", background=ACCENT_SOFT, foreground=ACCENT)
    style.map("Accent.TButton", background=[("active", "#12506a")])
    style.configure("Danger.TButton", background=DANGER_SOFT, foreground=DANGER)
    style.map("Danger.TButton", background=[("active", "#552525")])
    style.configure("Ghost.TButton", background=PANEL, foreground=MUTED)
    style.map("Ghost.TButton", background=[("active", PANEL_ALT)], foreground=[("active", TEXT)])
    style.configure("TRadiobutton", background=PANEL, foreground=MUTED,
                    font=FONTS["body_bold"], padding=(6, 4))
    style.map("TRadiobutton",
              background=[("active", PANEL_ALT)],
              foreground=[("selected", ACCENT), ("active", TEXT)])
    style.configure("Treeview", background=PANEL_ALT, fieldbackground=PANEL_ALT,
                    foreground=TEXT, borderwidth=0, rowheight=24, font=FONTS["mono"])
    style.configure("Treeview.Heading", background=PANEL, foreground=MUTED,
                    borderwidth=0, font=FONTS["caption"])
    style.map("Treeview", background=[("selected", ACCENT_SOFT)],
              foreground=[("selected", ACCENT)])
    style.map("Treeview.Heading", background=[("active", PANEL)])
    style.configure("Vertical.TScrollbar", background=PANEL_ALT, troughcolor=BG,
                    borderwidth=0, arrowcolor=MUTED, width=10)
    style.configure("TSpinbox", fieldbackground=PANEL_ALT, background=PANEL_ALT,
                    foreground=TEXT, arrowcolor=MUTED, borderwidth=0, padding=4)
    style.configure("TSeparator", background=BORDER_SOFT)


def pill(parent: tk.Misc, text: str = "", fg: str = MUTED, bg: str = NEUTRAL_SOFT) -> tk.Label:
    """Label kecil berbentuk 'badge' status."""
    return tk.Label(parent, text=text, fg=fg, bg=bg, font=FONTS["pill"], padx=8, pady=2)


def set_pill(label: Any, text: str, fg: str, bg: str) -> None:
    """Memperbarui isi badge status."""
    label.configure(text=text, fg=fg, bg=bg)


def wrap_paragraph(label: tk.Label, container: Optional[tk.Misc] = None,
                   pad: int = 34) -> tk.Label:
    """Membuat label paragraf membungkus teks sesuai lebar kontainernya.

    Wraplength statis membuat label meminta lebar lebih besar dari jendela,
    sehingga teks terpotong. Di sini wraplength dihitung dari lebar kontainer
    (yang ditentukan layout, bukan isi label), jadi tidak ada osilasi layout.
    """
    holder = container if container is not None else label.master
    if int(label.cget("wraplength")) == 0:
        label.configure(wraplength=280)

    def on_configure(event: "tk.Event") -> None:
        width = max(event.width - pad, 90)
        if label.winfo_exists() and int(label.cget("wraplength")) != width:
            label.configure(wraplength=width)

    holder.bind("<Configure>", on_configure, add="+")
    return label


def text_label(parent: tk.Misc, text: str, **kwargs) -> tk.Label:
    """Label teks biasa dengan default tema gelap."""
    options = {"bg": PANEL, "fg": TEXT, "font": FONTS["body"], "anchor": "w", "justify": "left"}
    options.update(kwargs)
    return tk.Label(parent, text=text, **options)


class Toggle(tk.Canvas):
    """Saklar ON/OFF sederhana berbasis Canvas (pengganti checkbox)."""

    def __init__(self, parent: tk.Misc, value: bool = False,
                 command: Optional[Callable[[bool], None]] = None,
                 bg: str = PANEL, width: int = 46, height: int = 22) -> None:
        super().__init__(parent, width=width, height=height, bg=bg,
                         highlightthickness=0, bd=0, cursor="hand2")
        # catatan: atribut Tk seperti self._w JANGAN ditimpa (path widget internal)
        self._tw, self._th = width, height
        self._value = bool(value)
        self._command = command
        self._track = self.create_oval(0, 0, height, height, width=0)
        self._track2 = self.create_rectangle(height / 2, 0, width - height / 2, height, width=0)
        self._track3 = self.create_oval(width - height, 0, width, height, width=0)
        self._knob = self.create_oval(0, 0, 0, 0, width=0, fill="#ffffff")
        self.bind("<Button-1>", self._on_click)
        self._render()

    def _render(self) -> None:
        fill = ACCENT if self._value else "#2c3d51"
        for item in (self._track, self._track2, self._track3):
            self.itemconfigure(item, fill=fill)
        pad = 3
        d = self._th - 2 * pad
        x = (self._tw - self._th + pad) if self._value else pad
        self.coords(self._knob, x, pad, x + d, pad + d)
        self.itemconfigure(self._knob, fill="#0b1420" if self._value else "#8ba0b8")

    def _on_click(self, _event: "tk.Event") -> None:
        self._value = not self._value
        self._render()
        if self._command is not None:
            self._command(self._value)

    def set(self, value: bool, emit: bool = False) -> None:
        """Mengubah nilai saklar; emit=False agar tidak memicu callback (hindari loop)."""
        if self._value == bool(value):
            return
        self._value = bool(value)
        self._render()
        if emit and self._command is not None:
            self._command(self._value)

    def get(self) -> bool:
        return self._value


class ScrollableFrame(tk.Frame):
    """Area halaman yang bisa digulir vertikal; scrollbar hanya tampil bila perlu."""

    def __init__(self, parent: tk.Misc, bg: str = BG) -> None:
        super().__init__(parent, bg=bg)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)
        self.vbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self._on_scroll)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.inner = tk.Frame(self.canvas, bg=bg)
        self._window = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self._vbar_shown = False
        self.inner.bind("<Configure>", self._on_inner)
        self.canvas.bind("<Configure>", self._on_canvas)

    def _on_inner(self, _event: "tk.Event") -> None:
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas(self, event: "tk.Event") -> None:
        self.canvas.itemconfigure(self._window, width=event.width)
        self._sync_scrollbar()

    def _on_scroll(self, first: float, last: float) -> None:
        self.vbar.set(first, last)
        self._sync_scrollbar()

    def _sync_scrollbar(self) -> None:
        """Menampilkan scrollbar hanya ketika isi lebih tinggi dari viewport."""
        needed = self.inner.winfo_reqheight() > self.canvas.winfo_height() + 2
        if needed and not self._vbar_shown:
            self.vbar.grid(row=0, column=1, sticky="ns")
            self._vbar_shown = True
        elif not needed and self._vbar_shown:
            self.vbar.grid_remove()
            self._vbar_shown = False
            self.canvas.yview_moveto(0)

    def scroll(self, units: int) -> None:
        self.canvas.yview_scroll(units, "units")


class Card(tk.Frame):
    """Kartu panel dengan judul dan isi."""

    def __init__(self, parent: tk.Misc, title: str = "", subtitle: str = "",
                 accent: str = BORDER) -> None:
        super().__init__(parent, bg=PANEL, highlightbackground=accent, highlightthickness=1, bd=0)
        self.body = tk.Frame(self, bg=PANEL)
        self.body.pack(fill="both", expand=True, padx=16, pady=14)
        if title:
            head = tk.Frame(self.body, bg=PANEL)
            head.pack(fill="x", anchor="w")
            tk.Label(head, text=title.upper(), bg=PANEL, fg=MUTED,
                     font=FONTS["caption"]).pack(side="left")
        if subtitle:
            wrap_paragraph(tk.Label(self.body, text=subtitle, bg=PANEL, fg=DIM,
                                    font=FONTS["small"], justify="left", anchor="w"),
                           self.body).pack(fill="x", pady=(4, 10))
        elif title:
            tk.Frame(self.body, bg=PANEL, height=10).pack(fill="x")


class SmartHomeApp:
    """Jendela utama: navigasi tiga halaman + sinkronisasi dengan SmartHome."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.home = self._new_home()
        self.events: deque = deque(maxlen=60)
        self._active_page = "dashboard"
        self._suppress = False

        root.title("Smart Home Automation — Simulasi Aljabar Boolean")
        root.configure(bg=BG)
        root.geometry("1180x780")
        root.minsize(1040, 660)

        init_fonts(root)
        setup_styles(root)

        self._build_shell()
        self._build_dashboard()
        self._build_settings()
        self._build_logic()

        self._log("Sesi GUI dimulai. Konfigurasi dimuat dari data/config.json.")
        self.refresh_all()
        self.show_page("dashboard")

    # -- state -------------------------------------------------------------
    def _new_home(self) -> SmartHome:
        """Membangun SmartHome baru dari konfigurasi tersimpan (fallback: default)."""
        try:
            config = load_config()
        except ValueError as error:
            print(f"Peringatan: {error} -- memakai konfigurasi default.")
            config = default_config()
        return SmartHome(config)

    def _log(self, message: str) -> None:
        self.events.appendleft((datetime.now().strftime("%H:%M:%S"), message))

    def _apply(self, action: Callable[[], Optional[str]]) -> None:
        """Menjalankan perubahan state lewat API simulasi, lalu menyegarkan UI."""
        self._suppress = True
        try:
            note = action()
        finally:
            self._suppress = False
        messages = self.home.refresh()
        if note:
            self._log(note)
        for message in messages:
            self._log(message)
        self.refresh_all()

    # -- kerangka: sidebar + area halaman ----------------------------------
    def _build_shell(self) -> None:
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

        sidebar = tk.Frame(self.root, bg=PANEL, width=214)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)

        brand = tk.Frame(sidebar, bg=PANEL)
        brand.pack(fill="x", padx=18, pady=(20, 6))
        tk.Label(brand, text="SMART HOME", bg=PANEL, fg=TEXT, font=FONTS["nav"]).pack(anchor="w")
        tk.Label(brand, text="Simulasi Aljabar Boolean", bg=PANEL, fg=DIM,
                 font=FONTS["small"]).pack(anchor="w")
        tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=14, pady=(14, 12))

        self.nav_items: Dict[str, Tuple[tk.Frame, tk.Frame, tk.Label]] = {}
        for key, label in PAGES:
            item = tk.Frame(sidebar, bg=PANEL, cursor="hand2")
            item.pack(fill="x", padx=8, pady=2)
            bar = tk.Frame(item, bg=PANEL, width=3)
            bar.pack(side="left", fill="y")
            text = tk.Label(item, text=label, bg=PANEL, fg=MUTED, font=FONTS["body"],
                            anchor="w", padx=12, pady=9)
            text.pack(side="left", fill="x", expand=True)
            for widget in (item, text, bar):
                widget.bind("<Button-1>", lambda _e, k=key: self.show_page(k))
            self.nav_items[key] = (item, bar, text)

        footer = tk.Frame(sidebar, bg=PANEL)
        footer.pack(side="bottom", fill="x", padx=16, pady=14)
        tk.Frame(footer, bg=BORDER, height=1).pack(fill="x", pady=(0, 10))
        self.footer_state = tk.Label(footer, text="", bg=PANEL, fg=DIM, font=FONTS["small"],
                                     justify="left", anchor="w", wraplength=180)
        self.footer_state.pack(fill="x")

        self.content = tk.Frame(self.root, bg=BG)
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        self.pages: Dict[str, ScrollableFrame] = {}
        for key, _label in PAGES:
            page = ScrollableFrame(self.content)
            page.grid(row=0, column=0, sticky="nsew")
            self.pages[key] = page
        self.root.bind_all("<Button-4>", lambda _e: self.pages[self._active_page].scroll(-2))
        self.root.bind_all("<Button-5>", lambda _e: self.pages[self._active_page].scroll(2))

    def show_page(self, key: str) -> None:
        """Menampilkan satu halaman dan menandai navigasi yang aktif."""
        self._active_page = key
        self.pages[key].tkraise()
        for name, (item, bar, label) in self.nav_items.items():
            active = name == key
            bar.configure(bg=ACCENT if active else PANEL)
            label.configure(fg=TEXT if active else MUTED,
                            bg=PANEL_ALT if active else PANEL)
            item.configure(bg=PANEL_ALT if active else PANEL)
        self.refresh_all()

    # -- PAGE 1: DASHBOARD --------------------------------------------------
    def _page_header(self, parent: tk.Misc, title: str, subtitle: str) -> tk.Frame:
        head = tk.Frame(parent, bg=BG)
        head.pack(fill="x", pady=(0, 16))
        tk.Label(head, text=title, bg=BG, fg=TEXT, font=FONTS["title"]).pack(anchor="w")
        wrap_paragraph(tk.Label(head, text=subtitle, bg=BG, fg=MUTED, font=FONTS["small"],
                                anchor="w", justify="left"), head).pack(anchor="w", pady=(2, 0))
        return head

    def _build_dashboard(self) -> None:
        root = self.pages["dashboard"].inner
        wrap = tk.Frame(root, bg=BG)
        wrap.pack(fill="both", expand=True, padx=24, pady=22)

        head = self._page_header(wrap, "Dashboard", "Ringkasan kondisi simulasi rumah saat ini.")
        self.dash_stamp = tk.Label(head, text="", bg=BG, fg=DIM, font=FONTS["small"])
        self.dash_stamp.place(relx=1.0, rely=0.0, anchor="ne")

        cards = tk.Frame(wrap, bg=BG)
        cards.pack(fill="x")
        for index in range(4):
            cards.grid_columnconfigure(index, weight=1, uniform="stat")

        self.stat: Dict[str, Tuple[tk.Label, tk.Label, tk.Frame]] = {}
        specs = [
            ("security", "Keamanan"),
            ("lighting", "Pencahayaan"),
            ("devices", "Perangkat aktif"),
            ("energy", "Energi (simulasi)"),
        ]
        for index, (key, title) in enumerate(specs):
            card = tk.Frame(cards, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
            card.grid(row=0, column=index, sticky="nsew", padx=(0 if index == 0 else 6, 0))
            inner = tk.Frame(card, bg=PANEL)
            inner.pack(fill="both", expand=True, padx=14, pady=12)
            tk.Label(inner, text=title.upper(), bg=PANEL, fg=MUTED,
                     font=FONTS["caption"]).pack(anchor="w")
            value = tk.Label(inner, text="—", bg=PANEL, fg=TEXT, font=FONTS["value"])
            value.pack(anchor="w", pady=(6, 2))
            detail = wrap_paragraph(tk.Label(inner, text="", bg=PANEL, fg=DIM,
                                             font=FONTS["small"], anchor="w", justify="left"),
                                    inner)
            detail.pack(anchor="w", fill="x")
            self.stat[key] = (value, detail, card)

        mid = tk.Frame(wrap, bg=BG)
        mid.pack(fill="both", expand=True, pady=(16, 0))
        mid.grid_columnconfigure(0, weight=1, uniform="mid")
        mid.grid_columnconfigure(1, weight=1, uniform="mid")

        sensor_card = Card(mid, "Status Sensor", "Sensor yang benar-benar ada pada simulasi.")
        sensor_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        self.sensor_pills: Dict[str, tk.Label] = {}
        for field, label, _yes, _no in SENSOR_ROWS:
            row = tk.Frame(sensor_card.body, bg=PANEL)
            row.pack(fill="x", pady=3)
            text_label(row, label, bg=PANEL, fg=MUTED, font=FONTS["small"]).pack(side="left")
            badge = pill(row)
            badge.pack(side="right")
            self.sensor_pills[field] = badge

        status_card = Card(mid, "Status Sistem", "Keputusan yang dihitung modul asli.")
        status_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self.status_rows: Dict[str, Tuple[tk.Misc, tk.Misc]] = {}
        for key, label in (("security", "Keamanan"), ("lighting", "Pencahayaan"),
                           ("eco", "Hemat energi"), ("system", "Sistem")):
            row = tk.Frame(status_card.body, bg=PANEL)
            row.pack(fill="x", pady=3)
            text_label(row, label, bg=PANEL, fg=MUTED, font=FONTS["small"]).pack(side="left")
            badge = pill(row)
            badge.pack(side="right")
            self.status_rows[key] = (badge, badge)
        self.status_note = wrap_paragraph(text_label(status_card.body, "", bg=PANEL, fg=DIM,
                                                    font=FONTS["small"]), status_card.body)
        self.status_note.pack(fill="x", pady=(8, 0))

        activity = Card(wrap, "Aktivitas Terakhir", "Perubahan otomatis dari refresh() simulasi.")
        activity.pack(fill="both", expand=True, pady=(16, 0))
        self.activity_text = tk.Text(activity.body, height=8, width=1, bg=PANEL_ALT, fg=TEXT,
                                     font=FONTS["mono"], bd=0, highlightthickness=0,
                                     padx=10, pady=8, wrap="word")
        self.activity_text.pack(fill="both", expand=True)
        self.activity_text.tag_configure("time", foreground=DIM)
        self.activity_text.configure(state="disabled")

    def update_dashboard(self) -> None:
        home = self.home
        state = home.state
        security = evaluate_security(state.security_mode, state.door_open, state.motion_detected)
        lighting = evaluate_lighting(home.mode, state.occupied, state.dark)
        active = [d for d in home.manager.devices if d.is_on]
        energy = total_energy_kwh(home.manager)
        context = home.context()

        # Kartu 1: keamanan
        value, detail, card = self.stat["security"]
        if security.alarm_active:
            value.configure(text="ALARM AKTIF", fg=DANGER)
            card.configure(highlightbackground=DANGER)
        elif state.security_mode:
            value.configure(text="AMAN", fg=OK)
            card.configure(highlightbackground=OK_SOFT)
        else:
            value.configure(text="NONAKTIF", fg=MUTED)
            card.configure(highlightbackground=BORDER)
        detail.configure(text=security.reason)

        # Kartu 2: pencahayaan
        value, detail, card = self.stat["lighting"]
        value.configure(text="MENYALA" if lighting.lamp_on else "MATI",
                        fg=ACCENT if lighting.lamp_on else MUTED)
        card.configure(highlightbackground=ACCENT_SOFT if lighting.lamp_on else BORDER)
        detail.configure(text=f"Mode {home.mode.value} — {lighting.reason}")

        # Kartu 3: perangkat aktif
        value, detail, card = self.stat["devices"]
        total = len(home.manager.devices)
        value.configure(text=f"{len(active)} / {total}", fg=TEXT)
        card.configure(highlightbackground=BORDER)
        names = ", ".join(d.spec.name for d in active) if active else "Tidak ada perangkat aktif"
        detail.configure(text=names)

        # Kartu 4: energi (SIMULASI)
        value, detail, card = self.stat["energy"]
        value.configure(text=f"{energy:.4f} kWh", fg=TEXT)
        card.configure(highlightbackground=BORDER)
        detail.configure(text="Total konsumsi hari simulasi (nilai simulasi, bukan pengukuran listrik).")

        # Sensor
        for field, _label, yes, no in SENSOR_ROWS:
            on = getattr(state, field)
            badge = self.sensor_pills[field]
            if on:
                fg, bg = (WARN, WARN_SOFT) if field in ("door_open", "door_open_redundant",
                                                        "motion_detected") else (ACCENT, ACCENT_SOFT)
                set_pill(badge, yes, fg, bg)
            else:
                set_pill(badge, no, MUTED, NEUTRAL_SOFT)

        # Status sistem
        sec_pill, _ = self.status_rows["security"]
        if security.alarm_active:
            set_pill(sec_pill, "ALARM AKTIF", DANGER, DANGER_SOFT)
        elif state.security_mode:
            set_pill(sec_pill, "SECURE", OK, OK_SOFT)
        else:
            set_pill(sec_pill, "MODE OFF", MUTED, NEUTRAL_SOFT)

        light_pill, _ = self.status_rows["lighting"]
        set_pill(light_pill, "LAMPU ON" if lighting.lamp_on else "LAMPU OFF",
                 ACCENT if lighting.lamp_on else MUTED,
                 ACCENT_SOFT if lighting.lamp_on else NEUTRAL_SOFT)

        eco_pill, _ = self.status_rows["eco"]
        eco_on = home.policy.shutdown_enabled or home.policy.limits_enabled
        set_pill(eco_pill, "AKTIF" if eco_on else "NONAKTIF",
                 OK if eco_on else MUTED, OK_SOFT if eco_on else NEUTRAL_SOFT)

        warnings = []
        if door_mismatch(state):
            warnings.append("sensor pintu tidak konsisten")
        if not state.motion_sensor_online:
            warnings.append("sensor gerak offline")
        if security.alarm_active:
            warnings.append("alarm aktif")
        system_pill, _ = self.status_rows["system"]
        set_pill(system_pill, "WARNING" if warnings else "NORMAL",
                 WARN if warnings else OK, WARN_SOFT if warnings else OK_SOFT)
        note = ("Perlu dicek: " + ", ".join(warnings) + ".") if warnings else \
            "Semua evaluasi Boolean berjalan normal."
        if not nonessential_allowed(context, home.policy):
            note += " Strategi 1 sedang memblokir perangkat Non-essential."
        self.status_note.configure(text=note)

        self.dash_stamp.configure(
            text=f"Pembaruan terakhir {datetime.now().strftime('%H:%M:%S')}")

        self.render_activity()

    def render_activity(self) -> None:
        """Menulis ulang daftar aktivitas (event-driven, tanpa polling)."""
        self.activity_text.configure(state="normal")
        self.activity_text.delete("1.0", "end")
        if not self.events:
            self.activity_text.insert("end", "Belum ada aktivitas.\n", ("time",))
        for stamp, message in self.events:
            self.activity_text.insert("end", f"{stamp}  ", ("time",))
            self.activity_text.insert("end", message + "\n")
        self.activity_text.configure(state="disabled")

    # -- PAGE 2: SETTINGS ---------------------------------------------------
    def _build_settings(self) -> None:
        root = self.pages["settings"].inner
        wrap = tk.Frame(root, bg=BG)
        wrap.pack(fill="both", expand=True, padx=24, pady=22)
        self._page_header(wrap, "Pengaturan",
                          "Ubah input simulasi. Setiap perubahan diproses oleh logika yang sudah ada.")

        grid = tk.Frame(wrap, bg=BG)
        grid.pack(fill="both", expand=True)
        grid.grid_columnconfigure(0, weight=1, uniform="col")
        grid.grid_columnconfigure(1, weight=1, uniform="col")
        left = tk.Frame(grid, bg=BG)
        right = tk.Frame(grid, bg=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
        right.grid(row=0, column=1, sticky="nsew", padx=(7, 0))

        # --- Sensor configuration
        sensor_card = Card(left, "Konfigurasi Sensor", "Nilai sensor dan kondisi rumah.")
        sensor_card.pack(fill="x")
        self.sensor_toggles: Dict[str, Toggle] = {}
        for field, label, yes, no in SENSOR_ROWS:
            row = tk.Frame(sensor_card.body, bg=PANEL)
            row.pack(fill="x", pady=4)
            text_label(row, label, bg=PANEL).pack(side="left")
            toggle = Toggle(row, value=getattr(self.home.state, field),
                            command=lambda value, f=field: self.on_sensor(f, value))
            toggle.pack(side="right")
            self.sensor_toggles[field] = toggle

        # --- Security configuration
        sec_card = Card(left, "Keamanan", "Alarm = mode_keamanan AND (pintu OR gerak).")
        sec_card.pack(fill="x", pady=(14, 0))
        row = tk.Frame(sec_card.body, bg=PANEL)
        row.pack(fill="x")
        text_label(row, "Mode keamanan", bg=PANEL).pack(side="left")
        self.security_toggle = Toggle(row, value=self.home.state.security_mode,
                                     command=self.on_security_mode)
        self.security_toggle.pack(side="right")
        sec_state = tk.Frame(sec_card.body, bg=PANEL)
        sec_state.pack(fill="x", pady=(10, 0))
        self.security_pill = pill(sec_state)
        self.security_pill.pack(side="left")
        self.security_reason = wrap_paragraph(text_label(sec_card.body, "", bg=PANEL, fg=DIM,
                                                         font=FONTS["small"]), sec_card.body)
        self.security_reason.pack(fill="x", pady=(8, 0))

        # --- Lighting configuration
        light_card = Card(left, "Pencahayaan", "lamp_on = occupied AND dark (mode AUTO).")
        light_card.pack(fill="x", pady=(14, 0))
        modes = tk.Frame(light_card.body, bg=PANEL)
        modes.pack(fill="x")
        self.mode_var = tk.StringVar(value=self.home.mode.value)
        for mode in LightingMode:
            ttk.Radiobutton(modes, text=mode.value, value=mode.value, variable=self.mode_var,
                            style="TRadiobutton", command=self.on_lighting_mode
                            ).pack(side="left", padx=(0, 6))
        light_state = tk.Frame(light_card.body, bg=PANEL)
        light_state.pack(fill="x", pady=(10, 0))
        self.lighting_pill = pill(light_state)
        self.lighting_pill.pack(side="left")
        self.lighting_reason = wrap_paragraph(text_label(light_card.body, "", bg=PANEL, fg=DIM,
                                                         font=FONTS["small"]), light_card.body)
        self.lighting_reason.pack(fill="x", pady=(8, 0))

        # --- Appliances
        app_card = Card(right, "Perangkat", "Kebijakan essential/conditional/non-essential tetap berlaku.")
        app_card.pack(fill="x")
        self.device_card_body = app_card.body
        self.device_rows: Dict[str, Dict[str, tk.Misc]] = {}
        self._rebuild_device_rows()

        # --- Energy management
        energy_card = Card(right, "Manajemen Energi", "Strategi hemat energi dan waktu simulasi.")
        energy_card.pack(fill="x", pady=(14, 0))

        row = tk.Frame(energy_card.body, bg=PANEL)
        row.pack(fill="x", pady=3)
        text_label(row, "Mode hemat energi", bg=PANEL).pack(side="left")
        self.eco_toggle = Toggle(row, value=self.home.state.energy_saving_mode,
                                command=self.on_energy_saving)
        self.eco_toggle.pack(side="right")

        row = tk.Frame(energy_card.body, bg=PANEL)
        row.pack(fill="x", pady=3)
        text_label(row, "Strategy 1 — shutdown Non-essential", bg=PANEL).pack(side="left")
        self.strategy1_toggle = Toggle(row, value=self.home.policy.shutdown_enabled,
                                       command=lambda v: self.on_strategy("shutdown", v))
        self.strategy1_toggle.pack(side="right")

        row = tk.Frame(energy_card.body, bg=PANEL)
        row.pack(fill="x", pady=3)
        text_label(row, "Strategy 2 — batas penggunaan", bg=PANEL).pack(side="left")
        self.strategy2_toggle = Toggle(row, value=self.home.policy.limits_enabled,
                                       command=lambda v: self.on_strategy("limits", v))
        self.strategy2_toggle.pack(side="right")

        self.energy_note = wrap_paragraph(text_label(energy_card.body, "", bg=PANEL, fg=DIM,
                                                     font=FONTS["small"]), energy_card.body)
        self.energy_note.pack(fill="x", pady=(10, 0))

        time_row = tk.Frame(energy_card.body, bg=PANEL)
        time_row.pack(fill="x", pady=(12, 0))
        text_label(time_row, "Majukan waktu", bg=PANEL).pack(side="left")
        self.minutes_var = tk.StringVar(value="30")
        ttk.Spinbox(time_row, from_=1, to=1440, increment=10, width=5,
                    textvariable=self.minutes_var, style="TSpinbox").pack(side="left", padx=(10, 6))
        ttk.Button(time_row, text="Majukan", style="Accent.TButton",
                   command=self.on_advance).pack(side="left")
        ttk.Button(time_row, text="Hari baru", style="Ghost.TButton",
                   command=self.on_new_day).pack(side="left", padx=(6, 0))

        # --- Reset
        reset_card = Card(right, "Reset Simulasi", "Mengembalikan state ke kondisi awal config.")
        reset_card.pack(fill="x", pady=(14, 0))
        ttk.Button(reset_card.body, text="Reset ke kondisi awal", style="Danger.TButton",
                   command=self.on_reset).pack(anchor="w")
        wrap_paragraph(text_label(reset_card.body,
                                  "Perangkat kembali OFF (Essential ON), sensor kembali default, "
                                  "penghitung harian nol.", bg=PANEL, fg=DIM,
                                  font=FONTS["small"]), reset_card.body).pack(fill="x", pady=(8, 0))

    def _rebuild_device_rows(self) -> None:
        """Membangun ulang daftar perangkat (dipakai saat start dan setelah reset)."""
        for row in getattr(self, "_device_row_frames", []):
            row.destroy()
        self._device_row_frames: List[tk.Frame] = []
        self.device_rows.clear()
        for device in self.home.manager.devices:
            self._device_row_frames.append(self._build_device_row(self.device_card_body, device))

    def _build_device_row(self, parent: tk.Misc, device: Appliance) -> tk.Frame:
        name = device.spec.name
        row = tk.Frame(parent, bg=PANEL)
        row.pack(fill="x", pady=(0, 10))
        top = tk.Frame(row, bg=PANEL)
        top.pack(fill="x")
        text_label(top, name, bg=PANEL, font=FONTS["body_bold"]).pack(side="left")
        state_pill = pill(top)
        state_pill.pack(side="right")
        button = ttk.Button(top, text="—", width=9,
                            command=lambda n=name: self.on_device(n))
        button.pack(side="right", padx=(0, 8))
        meta = wrap_paragraph(text_label(row, "", bg=PANEL, fg=DIM, font=FONTS["small"]), row)
        meta.pack(fill="x", pady=(3, 0))
        self.device_rows[name] = {"pill": state_pill, "button": button, "meta": meta}
        return row

    # -- PAGE 3: LOGIC ------------------------------------------------------
    def _build_logic(self) -> None:
        root = self.pages["logic"].inner
        wrap = tk.Frame(root, bg=BG)
        wrap.pack(fill="both", expand=True, padx=24, pady=22)
        self._page_header(
            wrap, "Logika & Demonstrasi",
            "Enam operator Boolean, tabel kebenaran, dan pemetaan ke aturan simulasi yang sebenarnya.")

        chain = Card(wrap, "Alur Evaluasi")
        chain.pack(fill="x")
        flow = tk.Frame(chain.body, bg=PANEL)
        flow.pack(fill="x", pady=(4, 0))
        steps = ["Input sensor", "Evaluasi Boolean", "Keputusan sistem", "Output aktuator"]
        for index, step in enumerate(steps):
            text_label(flow, step, bg=PANEL_ALT, fg=TEXT, font=FONTS["small"],
                       padx=10, pady=5).pack(side="left")
            if index < len(steps) - 1:
                text_label(flow, "→", bg=PANEL, fg=ACCENT, font=FONTS["body_bold"]).pack(
                    side="left", padx=6)
        self.chain_note = wrap_paragraph(text_label(chain.body, "", bg=PANEL, fg=DIM,
                                                    font=FONTS["small"]), chain.body)
        self.chain_note.pack(fill="x", pady=(10, 0))

        # --- A. Laboratorium operator
        lab = Card(wrap, "A. Laboratorium Operator Boolean",
                   "Ubah input, hasil dihitung oleh boolean_operations.evaluate_operator().")
        lab.pack(fill="x", pady=(16, 0))

        selector = tk.Frame(lab.body, bg=PANEL)
        selector.pack(fill="x")
        self.operator_buttons: Dict[str, tk.Label] = {}
        for name in OPERATOR_NAMES:
            chip = tk.Label(selector, text=name, bg=PANEL_ALT, fg=MUTED, font=FONTS["body_bold"],
                            padx=14, pady=6, cursor="hand2")
            chip.pack(side="left", padx=(0, 6))
            chip.bind("<Button-1>", lambda _e, n=name: self.select_operator(n))
            self.operator_buttons[name] = chip

        body = tk.Frame(lab.body, bg=PANEL)
        body.pack(fill="x", pady=(14, 0))
        body.grid_columnconfigure(0, weight=1)
        body.grid_columnconfigure(1, weight=0)

        inputs = tk.Frame(body, bg=PANEL)
        inputs.grid(row=0, column=0, sticky="nw")

        self.operator_name = "AND"
        input_row = tk.Frame(inputs, bg=PANEL)
        input_row.pack(fill="x")
        self.input_a = True
        self.input_b = True
        self.input_a_label = tk.Label(input_row, text="1", bg=PANEL, fg=ACCENT,
                                      font=FONTS["mono_big"], width=3)
        self.input_a_label.pack(side="left")
        ttk.Button(input_row, text="A", width=3,
                   command=lambda: self.toggle_input("A")).pack(side="left", padx=(2, 14))
        self.input_b_label = tk.Label(input_row, text="1", bg=PANEL, fg=ACCENT,
                                      font=FONTS["mono_big"], width=3)
        self.input_b_label.pack(side="left")
        self.input_b_button = ttk.Button(input_row, text="B", width=3,
                                         command=lambda: self.toggle_input("B"))
        self.input_b_button.pack(side="left", padx=(2, 0))

        self.output_label = tk.Label(inputs, text="", bg=PANEL, fg=OK, font=FONTS["mono_big"],
                                     anchor="w", justify="left", width=1)
        self.output_label.pack(fill="x", pady=(10, 0))
        self.operator_note = wrap_paragraph(text_label(inputs, "", bg=PANEL, fg=MUTED,
                                                      font=FONTS["small"]), inputs)
        self.operator_note.pack(fill="x", pady=(6, 0))

        table_card = tk.Frame(body, bg=PANEL_ALT, highlightbackground=BORDER_SOFT,
                              highlightthickness=1)
        table_card.grid(row=0, column=1, sticky="ne", padx=(20, 0))
        tk.Label(table_card, text="TABEL KEBENARAN", bg=PANEL_ALT, fg=MUTED,
                 font=FONTS["caption"]).pack(anchor="w", padx=12, pady=(10, 6))
        self.truth_table = ttk.Treeview(table_card, show="headings", height=4,
                                        style="Treeview")
        self.truth_table.pack(padx=12, pady=(0, 12))
        self.truth_table.tag_configure("active", background=ACCENT_SOFT, foreground=ACCENT)

        # --- B. Pemetaan logika smart home
        mapping = Card(wrap, "B. Pemetaan Logika Smart Home",
                       "Rumus di bawah diambil langsung dari modul yang dipakai sistem, bukan dibuat ulang.")
        mapping.pack(fill="x", pady=(16, 0))
        self.rule_frame = tk.Frame(mapping.body, bg=PANEL)
        self.rule_frame.pack(fill="x")
        self.rule_widgets: List[Dict[str, tk.Label]] = []

    def _build_rule_row(self, name: str, tag: str) -> Dict[str, tk.Label]:
        card = tk.Frame(self.rule_frame, bg=PANEL_ALT, highlightbackground=BORDER_SOFT,
                        highlightthickness=1)
        card.pack(fill="x", pady=(0, 8))
        inner = tk.Frame(card, bg=PANEL_ALT)
        inner.pack(fill="x", padx=12, pady=10)
        header = tk.Frame(inner, bg=PANEL_ALT)
        header.pack(fill="x")
        title = tk.Label(header, text=name, bg=PANEL_ALT, fg=TEXT, font=FONTS["body_bold"])
        title.pack(side="left")
        result_pill = pill(header)
        result_pill.pack(side="right")
        tk.Label(header, text=tag, bg=PANEL_ALT, fg=ACCENT, font=FONTS["caption"]).pack(
            side="right", padx=(0, 10))
        expression = wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=ACCENT,
                                            font=FONTS["mono"], anchor="w", justify="left"), inner)
        expression.pack(fill="x", pady=(6, 4))
        values = wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=MUTED,
                                        font=FONTS["small"], anchor="w", justify="left"), inner)
        values.pack(fill="x")
        reason = wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=DIM,
                                        font=FONTS["small"], anchor="w", justify="left"), inner)
        reason.pack(fill="x", pady=(3, 0))
        return {"pill": result_pill, "expr": expression, "values": values, "reason": reason,
                "title": title}

    # -- interaksi ---------------------------------------------------------
    def on_sensor(self, field: str, value: bool) -> None:
        if self._suppress:
            return
        label = next(lbl for f, lbl, _y, _n in SENSOR_ROWS if f == field)
        self._apply(lambda: self._set_sensor(field, label, value))

    def _set_sensor(self, field: str, label: str, value: bool) -> str:
        setattr(self.home.state, field, value)
        return f"{label} diubah menjadi {'ON' if value else 'OFF'}."

    def on_security_mode(self, value: bool) -> None:
        if self._suppress:
            return
        self._apply(lambda: self._set_sensor("security_mode", "Mode keamanan", value))

    def on_energy_saving(self, value: bool) -> None:
        if self._suppress:
            return
        self._apply(lambda: self._set_sensor("energy_saving_mode", "Mode hemat energi", value))

    def on_lighting_mode(self) -> None:
        if self._suppress:
            return
        mode = LightingMode(self.mode_var.get())
        self._apply(lambda: self._set_lighting_mode(mode))

    def on_lighting_mode_value(self, mode_value: str) -> None:
        """Mengubah mode lampu dari nilai teks (dipakai juga oleh test GUI)."""
        self.mode_var.set(mode_value)
        self.on_lighting_mode()

    def _set_lighting_mode(self, mode: LightingMode) -> str:
        previous = self.home.mode
        self.home.mode = mode
        return f"Mode lampu: {previous.value} → {mode.value}."

    def on_strategy(self, which: str, value: bool) -> None:
        if self._suppress:
            return

        def action() -> str:
            if which == "shutdown":
                self.home.policy.shutdown_enabled = value
                return f"Strategy 1 (shutdown) {'ON' if value else 'OFF'}."
            self.home.policy.limits_enabled = value
            return f"Strategy 2 (batas penggunaan) {'ON' if value else 'OFF'}."

        self._apply(action)

    def on_device(self, name: str) -> None:
        if self._suppress:
            return

        def action() -> str:
            device = self.home.manager.find(name)
            if device.is_on:
                if device.spec.category == CATEGORY_ESSENTIAL:
                    return f"Ditolak: {name} perangkat esensial, harus tetap aktif."
                self.home.manager.turn_off(name)
                return f"{name} dimatikan."
            decision = request_turn_on(self.home.manager, name, self.home.context(),
                                       self.home.policy)
            prefix = "Berhasil dinyalakan. " if decision.allowed else "Ditolak. "
            return prefix + decision.reason

        self._apply(action)

    def on_advance(self) -> None:
        if self._suppress:
            return
        raw = self.minutes_var.get().strip()
        if not raw.isdigit() or int(raw) <= 0:
            messagebox.showwarning("Waktu simulasi", "Masukkan jumlah menit (bilangan bulat > 0).",
                                   parent=self.root)
            return
        minutes = min(int(raw), 1440)

        def action() -> str:
            for _ in range(minutes):
                self.home.manager.advance_minutes(1)
                for message in self.home.refresh():
                    self._log(message)
            return f"Waktu simulasi dimajukan {minutes} menit."

        self._apply(action)

    def on_new_day(self) -> None:
        if self._suppress:
            return

        def action() -> str:
            self.home.manager.reset_day()
            return "Hari simulasi baru: penghitung harian di-reset."

        self._apply(action)

    def on_reset(self) -> None:
        if not messagebox.askyesno(
                "Reset simulasi",
                "Kembalikan semua sensor, mode, dan perangkat ke kondisi awal?\n"
                "Perubahan yang belum disimpan pada config akan hilang dari sesi ini.",
                parent=self.root):
            return
        self.home = self._new_home()
        self._rebuild_device_rows()
        self._log("Simulasi di-reset ke kondisi awal.")
        self.refresh_all()

    def select_operator(self, name: str) -> None:
        self.operator_name = name
        self._render_operator()

    def toggle_input(self, which: str) -> None:
        if which == "A":
            self.input_a = not self.input_a
        else:
            self.input_b = not self.input_b
        self._render_operator()

    def _render_operator(self) -> None:
        name = self.operator_name
        arity = operator_arity(name)
        for key, chip in self.operator_buttons.items():
            active = key == name
            chip.configure(bg=ACCENT_SOFT if active else PANEL_ALT,
                           fg=ACCENT if active else MUTED)
        self.input_a_label.configure(text="1" if self.input_a else "0",
                                     fg=ACCENT if self.input_a else DIM)
        if arity == 1:
            self.input_b_label.pack_forget()
            self.input_b_button.pack_forget()
        else:
            self.input_b_label.pack(side="left")
            self.input_b_button.pack(side="left", padx=(2, 0))
            self.input_b_label.configure(text="1" if self.input_b else "0",
                                         fg=ACCENT if self.input_b else DIM)

        args = (self.input_a,) if arity == 1 else (self.input_a, self.input_b)
        result = evaluate_operator(name, *args)
        shown = ", ".join(str(int(v)) for v in args)
        self.output_label.configure(
            text=f"{name}({shown}) = {int(result)}",
            fg=OK if result else DANGER)
        self.operator_note.configure(text=OPERATOR_INFO[name])

        columns = ("A", "OUT") if arity == 1 else ("A", "B", "OUT")
        self.truth_table.configure(columns=columns)
        for column in columns:
            self.truth_table.heading(column, text=column)
            self.truth_table.column(column, width=52 if column != "OUT" else 72,
                                    minwidth=44, stretch=False, anchor="center")
        self.truth_table.delete(*self.truth_table.get_children())
        for index, (inputs, output) in enumerate(truth_table(name)):
            row_values = tuple(str(int(v)) for v in inputs) + (str(int(output)),)
            tag = "active" if inputs == args else ""
            self.truth_table.insert("", "end", iid=f"row{index}", values=row_values, tags=(tag,))

    def update_logic(self) -> None:
        """Memetakan state simulasi ke rumus Boolean yang benar-benar dipakai kode."""
        self._render_operator()
        home = self.home
        state = home.state
        context = home.context()
        security = evaluate_security(state.security_mode, state.door_open, state.motion_detected)
        lighting = evaluate_lighting(home.mode, state.occupied, state.dark)
        mismatch = door_mismatch(state)
        quiet = no_activity(state)
        incomplete = diagnostics_incomplete(state)
        allowed_nonessential = nonessential_allowed(context, home.policy)

        bool_text = lambda v: "TRUE (1)" if v else "FALSE (0)"

        rules = [
            ("Alarm keamanan", "security · AND · OR",
             "alarm_active = security_mode AND (door_open OR motion_detected)",
             f"security_mode={int(state.security_mode)}  door_open={int(state.door_open)}  "
             f"motion_detected={int(state.motion_detected)}\n"
             f"activity_detected = {int(security.activity_detected)}  →  "
             f"alarm_active = {bool_text(security.alarm_active)}",
             security.reason),
            ("Lampu otomatis (AUTO)", "lighting · AND",
             "lamp_on = occupied AND dark    (dipakai hanya saat mode AUTO)",
             f"mode={home.mode.value}  occupied={int(state.occupied)}  dark={int(state.dark)}\n"
             f"auto_decision = {bool_text(lighting.auto_decision)}  →  "
             f"lamp_on = {bool_text(lighting.lamp_on)}",
             lighting.reason),
            ("Diagnostik sensor pintu", "sensors · XOR",
             "door_mismatch = door_open XOR door_open_redundant",
             f"door_open={int(state.door_open)}  door_open_redundant={int(state.door_open_redundant)}"
             f"  →  door_mismatch = {bool_text(mismatch)}",
             "TRUE berarti kedua sensor pintu memberi hasil berbeda; ini penanda untuk diperiksa, "
             "bukan bukti sensor tertentu rusak. Nilai ini tidak memicu aktuator."),
            ("Deteksi tidak ada aktivitas", "sensors · NOR",
             "no_activity = NOR(door_open, motion_detected)",
             f"door_open={int(state.door_open)}  motion_detected={int(state.motion_detected)}"
             f"  →  no_activity = {bool_text(quiet)}",
             "TRUE berarti pintu tertutup dan tidak ada gerakan: kondisi rumah benar-benar sepi."),
            ("Kelengkapan diagnostik", "sensors · NAND · NOT",
             "diagnostics_incomplete = NAND(NOT door_mismatch, motion_sensor_online)",
             f"door_consistent={int(not mismatch)}  motion_sensor_online="
             f"{int(state.motion_sensor_online)}  →  "
             f"diagnostics_incomplete = {bool_text(incomplete)}",
             "TRUE berarti tidak semua kondisi diagnostik terpenuhi (sensor pintu tidak konsisten "
             "atau sensor gerak offline)."),
            ("Shutdown Non-essential (Strategy 1)", "energy · AND · NOT",
             "nonessential_allowed = occupied AND NOT energy_saving_mode",
             f"occupied={int(context.occupied)}  energy_saving_mode="
             f"{int(context.energy_saving_mode)}  shutdown_enabled="
             f"{int(home.policy.shutdown_enabled)}\n"
             f"nonessential_allowed = {bool_text(allowed_nonessential)}",
             "Bila TRUE, perangkat Non-essential boleh menyala. Bila FALSE, perangkat "
             "Non-essential dimatikan otomatis oleh enforce_policy()."),
            ("Batas penggunaan (Strategy 2)", "energy · OR",
             "usage_blocked = duration_limit OR frequency_limit OR inactivity_exceeded",
             self._usage_summary(),
             "Ketiga flag berasal dari usage_flags(): data numerik (menit, jumlah aktivasi) "
             "dikonversi menjadi Boolean sebelum dievaluasi."),
            ("Perangkat Conditional", "energy · identity",
             "allowed = condition_met(condition, context)   # 'lamp' | 'occupied'",
             self._conditional_summary(context),
             "Perangkat Conditional hanya mengikuti kondisinya sendiri; tidak terkena "
             "Strategy 1 maupun Strategy 2."),
        ]

        while len(self.rule_widgets) < len(rules):
            self.rule_widgets.append(self._build_rule_row("", ""))
        for widget, (name, tag, expression, values, reason) in zip(self.rule_widgets, rules):
            widget["title"].configure(text=name)
            widget["expr"].configure(text=expression)
            widget["values"].configure(text=values)
            widget["reason"].configure(text=reason)
            result_text, ok = self._rule_result(name, security, lighting, mismatch, quiet,
                                                incomplete, allowed_nonessential, context)
            set_pill(widget["pill"], result_text,
                     OK if ok else MUTED, OK_SOFT if ok else NEUTRAL_SOFT)

        stop = self._next_action(context, security, lighting)
        self.chain_note.configure(
            text="Contoh alur saat ini: " + stop)

    def _rule_result(self, name, security, lighting, mismatch, quiet, incomplete,
                     allowed_nonessential, context) -> Tuple[str, bool]:
        mapping = {
            "Alarm keamanan": (security.alarm_active, "ALARM AKTIF", "ALARM MATI"),
            "Lampu otomatis (AUTO)": (lighting.lamp_on, "LAMPU ON", "LAMPU OFF"),
            "Diagnostik sensor pintu": (mismatch, "TIDAK KONSISTEN", "KONSISTEN"),
            "Deteksi tidak ada aktivitas": (quiet, "RUMAH SEPI", "ADA AKTIVITAS"),
            "Kelengkapan diagnostik": (incomplete, "PERLU DIPERIKSA", "LENGKAP"),
            "Shutdown Non-essential (Strategy 1)": (allowed_nonessential,
                                                    "DIIZINKAN", "DIBLOKIR"),
        }
        if name in mapping:
            value, yes, no = mapping[name]
            return (yes if value else no, value)
        if name == "Batas penggunaan (Strategy 2)":
            blocked = [d for d in self.home.manager.devices
                       if self._is_nonessential(d)
                       and any(usage_flags(d, activation=True))]
            return (f"{len(blocked)} DIBLOKIR" if blocked else "TIDAK ADA",
                    not blocked)
        # Perangkat Conditional
        devices = [d for d in self.home.manager.devices
                   if d.spec.category == CATEGORY_CONDITIONAL]
        ready = [d for d in devices if em.condition_met(d.spec.condition, context)]
        return (f"{len(ready)}/{len(devices)} SIAP", bool(devices) and len(ready) == len(devices))

    @staticmethod
    def _is_nonessential(device: Appliance) -> bool:
        return device.spec.category == CATEGORY_NON_ESSENTIAL

    def _usage_summary(self) -> str:
        lines = []
        for device in self.home.manager.devices:
            if not self._is_nonessential(device):
                continue
            duration, frequency, inactivity = usage_flags(device, activation=True)
            lines.append(f"{device.spec.name}: durasi={int(duration)} "
                         f"frekuensi={int(frequency)} inaktivitas={int(inactivity)}  →  "
                         f"usage_blocked={int(duration or frequency or inactivity)} "
                         f"(menit={device.minutes_today}, aktivasi={device.activations_today}, "
                         f"idle={device.idle_minutes})")
        return "\n".join(lines) if lines else "Tidak ada perangkat Non-essential pada konfigurasi."

    def _conditional_summary(self, context) -> str:
        lines = []
        for device in self.home.manager.devices:
            if device.spec.category != CATEGORY_CONDITIONAL:
                continue
            met = em.condition_met(device.spec.condition, context)
            lines.append(f"{device.spec.name}: condition='{device.spec.condition}'  →  "
                         f"terpenuhi={int(met)}")
        return "\n".join(lines) if lines else "Tidak ada perangkat Conditional pada konfigurasi."

    def _next_action(self, context, security, lighting) -> str:
        if security.alarm_active:
            return ("sensor mendeteksi aktivitas → alarm_active = TRUE → "
                    "sistem menandai status ALARM AKTIF di dashboard.")
        if lighting.lamp_on:
            return ("occupied AND dark → lamp_on = TRUE → Main Lighting dinyalakan otomatis "
                    "oleh refresh().")
        if not nonessential_allowed(context, self.home.policy):
            return ("occupied AND NOT energy_saving_mode = FALSE → perangkat Non-essential "
                    "dimatikan otomatis.")
        return ("semua input saat ini menghasilkan kondisi aman; tidak ada aktuator yang "
                "berubah pada evaluasi terakhir.")

    # -- sinkronisasi tampilan ---------------------------------------------
    def refresh_all(self) -> None:
        """Menarik ulang state dari simulasi lalu memperbarui seluruh tampilan."""
        self._suppress = True
        try:
            self._sync_settings()
        finally:
            self._suppress = False
        self.update_dashboard()
        self.update_logic()
        coverage = f"{sum(1 for d in self.home.manager.devices if d.is_on)}/"\
                   f"{len(self.home.manager.devices)} perangkat aktif\n"\
                   f"Mode lampu: {self.home.mode.value}\n"\
                   f"Keamanan: {'ON' if self.home.state.security_mode else 'OFF'}"
        self.footer_state.configure(text=coverage)

    def _sync_settings(self) -> None:
        home = self.home
        state = home.state
        for field, _label, _yes, _no in SENSOR_ROWS:
            self.sensor_toggles[field].set(getattr(state, field))
        self.security_toggle.set(state.security_mode)
        self.eco_toggle.set(state.energy_saving_mode)
        self.strategy1_toggle.set(home.policy.shutdown_enabled)
        self.strategy2_toggle.set(home.policy.limits_enabled)
        self.mode_var.set(home.mode.value)

        security = evaluate_security(state.security_mode, state.door_open, state.motion_detected)
        if security.alarm_active:
            set_pill(self.security_pill, "ALARM AKTIF", DANGER, DANGER_SOFT)
        elif state.security_mode:
            set_pill(self.security_pill, "AMAN / SECURE", OK, OK_SOFT)
        else:
            set_pill(self.security_pill, "MODE KEAMANAN OFF", MUTED, NEUTRAL_SOFT)
        self.security_reason.configure(text=security.reason)

        lighting = evaluate_lighting(home.mode, state.occupied, state.dark)
        set_pill(self.lighting_pill, "LAMPU ON" if lighting.lamp_on else "LAMPU OFF",
                 ACCENT if lighting.lamp_on else MUTED,
                 ACCENT_SOFT if lighting.lamp_on else NEUTRAL_SOFT)
        self.lighting_reason.configure(text=lighting.reason)

        context = home.context()
        self.energy_note.configure(
            text=f"nonessential_allowed = occupied AND NOT energy_saving_mode → "
                 f"{int(nonessential_allowed(context, home.policy))}   |   "
                 f"total kWh hari ini (simulasi): {total_energy_kwh(home.manager):.4f}")

        for device in home.manager.devices:
            widgets = self.device_rows[device.spec.name]
            decision = em.evaluate_device(device, context, home.policy,
                                          activation=not device.is_on)
            if device.is_on:
                set_pill(widgets["pill"], "ON", ACCENT, ACCENT_SOFT)
                widgets["button"].configure(text="Matikan")
            else:
                set_pill(widgets["pill"], "OFF", MUTED, NEUTRAL_SOFT)
                widgets["button"].configure(text="Nyalakan")
            widgets["meta"].configure(
                text=f"{device.spec.category} · {device.spec.power_w:.0f} W · "
                     f"{device.minutes_today} menit hari ini\n{decision.reason}")


def main() -> None:
    """Menjalankan aplikasi GUI."""
    root = tk.Tk()
    SmartHomeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()