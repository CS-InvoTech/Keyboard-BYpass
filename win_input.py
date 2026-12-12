"""Windows OS-level keyboard input, click detection, and global hotkey helpers."""

from __future__ import annotations

import ctypes
from ctypes import wintypes
from enum import Enum
import random
import threading
import time
from typing import Callable, Iterable, Optional

user32 = ctypes.WinDLL("user32", use_last_error=True)

ULONG_PTR = ctypes.c_size_t

INPUT_MOUSE = 0
INPUT_KEYBOARD = 1
INPUT_HARDWARE = 2

KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
KEYEVENTF_SCANCODE = 0x0008

VK_LBUTTON = 0x01
VK_TAB = 0x09
VK_RETURN = 0x0D
VK_SHIFT = 0x10
VK_CONTROL = 0x11
VK_MENU = 0x12  # Alt
VK_ESCAPE = 0x1B
VK_LWIN = 0x5B
VK_RWIN = 0x5C

GA_ROOT = 2

MOD_ALT = 0x0001
MOD_CONTROL = 0x0002
MOD_NOREPEAT = 0x4000
WM_HOTKEY = 0x0312
WM_QUIT = 0x0012


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD),
    ]


class _INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT),
    ]


class INPUT(ctypes.Structure):
    _anonymous_ = ("union",)
    _fields_ = [
        ("type", wintypes.DWORD),
        ("union", _INPUT_UNION),
    ]


user32.SendInput.argtypes = (wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int)
user32.SendInput.restype = wintypes.UINT

user32.GetAsyncKeyState.argtypes = (ctypes.c_int,)
user32.GetAsyncKeyState.restype = wintypes.SHORT

user32.GetCursorPos.argtypes = (ctypes.POINTER(wintypes.POINT),)
user32.GetCursorPos.restype = wintypes.BOOL

user32.WindowFromPoint.argtypes = (wintypes.POINT,)
user32.WindowFromPoint.restype = wintypes.HWND

user32.GetAncestor.argtypes = (wintypes.HWND, wintypes.UINT)
user32.GetAncestor.restype = wintypes.HWND

user32.GetForegroundWindow.argtypes = ()
user32.GetForegroundWindow.restype = wintypes.HWND

user32.GetWindowRect.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.RECT))
user32.GetWindowRect.restype = wintypes.BOOL

user32.RegisterHotKey.argtypes = (
    wintypes.HWND,
    ctypes.c_int,
    wintypes.UINT,
    wintypes.UINT,
)
user32.RegisterHotKey.restype = wintypes.BOOL

user32.UnregisterHotKey.argtypes = (wintypes.HWND, ctypes.c_int)
user32.UnregisterHotKey.restype = wintypes.BOOL

user32.GetMessageW.argtypes = (
    ctypes.POINTER(wintypes.MSG),
    wintypes.HWND,
    wintypes.UINT,
    wintypes.UINT,
)
user32.GetMessageW.restype = wintypes.BOOL

user32.PeekMessageW.argtypes = (
    ctypes.POINTER(wintypes.MSG),
    wintypes.HWND,
    wintypes.UINT,
    wintypes.UINT,
    wintypes.UINT,
)
user32.PeekMessageW.restype = wintypes.BOOL

user32.PostThreadMessageW.argtypes = (
    wintypes.DWORD,
    wintypes.UINT,
    wintypes.WPARAM,
    wintypes.LPARAM,
)
user32.PostThreadMessageW.restype = wintypes.BOOL

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
kernel32.GetCurrentThreadId.argtypes = ()
kernel32.GetCurrentThreadId.restype = wintypes.DWORD


class ClickOutcome(Enum):
    EXTERNAL_CLICK = "external_click"
    CANCELLED = "cancelled"


def is_key_pressed(vk: int) -> bool:
    """Return True if the given virtual key is currently held down."""
    return bool(user32.GetAsyncKeyState(vk) & 0x8000)


def get_cursor_pos() -> wintypes.POINT:
    pt = wintypes.POINT()
    if not user32.GetCursorPos(ctypes.byref(pt)):
        raise ctypes.WinError(ctypes.get_last_error())
    return pt


def is_point_inside_window(hwnd: int, pt: wintypes.POINT) -> bool:
    """Check whether screen coordinate `pt` belongs to `hwnd` or its child widgets."""
    if not hwnd:
        return False
    target_hwnd = user32.WindowFromPoint(pt)
    if target_hwnd:
        root_hwnd = user32.GetAncestor(target_hwnd, GA_ROOT)
        if root_hwnd == hwnd or target_hwnd == hwnd:
            return True
    rect = wintypes.RECT()
    if user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        if rect.left <= pt.x <= rect.right and rect.top <= pt.y <= rect.bottom:
            # Only treat rect match as inside if WindowFromPoint wasn't clearly another root window
            if not target_hwnd:
                return True
    return False


def _make_vk_input(vk: int, key_up: bool = False) -> INPUT:
    flags = KEYEVENTF_KEYUP if key_up else 0
    return INPUT(
        type=INPUT_KEYBOARD,
        ki=KEYBDINPUT(wVk=vk, wScan=0, dwFlags=flags, time=0, dwExtraInfo=0),
    )


def _make_unicode_input(code_unit: int, key_up: bool = False) -> INPUT:
    flags = KEYEVENTF_UNICODE | (KEYEVENTF_KEYUP if key_up else 0)
    return INPUT(
        type=INPUT_KEYBOARD,
        ki=KEYBDINPUT(wVk=0, wScan=code_unit, dwFlags=flags, time=0, dwExtraInfo=0),
    )


def send_inputs(inputs: Iterable[INPUT]) -> int:
    """Dispatch a sequence of INPUT structs through Win32 SendInput."""
    items = list(inputs)
    if not items:
        return 0
    arr = (INPUT * len(items))(*items)
    sent = user32.SendInput(len(items), arr, ctypes.sizeof(INPUT))
    if sent != len(items):
        err = ctypes.get_last_error()
        raise OSError(err, f"SendInput sent {sent}/{len(items)} events (WinError {err})")
    return sent


def normalize_text(text: str) -> str:
    """Normalize CRLF/CR line endings to LF for consistent keystroke emission."""
    return text.replace("\r\n", "\n").replace("\r", "\n")


def build_char_inputs(ch: str, shift_enter: bool = False) -> list[INPUT]:
    """Build Win32 INPUT events for a single character."""
    if ch == "\n":
        if shift_enter:
            return [
                _make_vk_input(VK_SHIFT, key_up=False),
                _make_vk_input(VK_RETURN, key_up=False),
                _make_vk_input(VK_RETURN, key_up=True),
                _make_vk_input(VK_SHIFT, key_up=True),
            ]
        return [
            _make_vk_input(VK_RETURN, key_up=False),
            _make_vk_input(VK_RETURN, key_up=True),
        ]
    if ch == "\t":
        return [
            _make_vk_input(VK_TAB, key_up=False),
            _make_vk_input(VK_TAB, key_up=True),
        ]

    # Encode as UTF-16LE so BMP and surrogate-pair characters (e.g. emoji) work cleanly.
    raw = ch.encode("utf-16-le")
    events: list[INPUT] = []
    for i in range(0, len(raw), 2):
        code_unit = int.from_bytes(raw[i : i + 2], "little")
        events.append(_make_unicode_input(code_unit, key_up=False))
        events.append(_make_unicode_input(code_unit, key_up=True))
    return events


def wait_modifiers_released(timeout: float = 1.0) -> None:
    """Wait briefly if Ctrl/Alt/Shift/Win are held so typed keys aren't modified."""
    modifiers = (VK_CONTROL, VK_MENU, VK_SHIFT, VK_LWIN, VK_RWIN)
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if not any(is_key_pressed(vk) for vk in modifiers):
            return
        time.sleep(0.015)


def wait_for_external_click(
    app_hwnd: int,
    stop_event: threading.Event,
    focus_settle_sec: float = 0.15,
    poll_sec: float = 0.015,
) -> ClickOutcome:
    """Wait until the user clicks (press+release) outside `app_hwnd`, or cancels."""
    # Ensure the click that activated the Type button has already been released.
    while is_key_pressed(VK_LBUTTON):
        if stop_event.is_set() or is_key_pressed(VK_ESCAPE):
            return ClickOutcome.CANCELLED
        time.sleep(poll_sec)

    while not stop_event.is_set():
        if is_key_pressed(VK_ESCAPE):
            return ClickOutcome.CANCELLED

        if is_key_pressed(VK_LBUTTON):
            pt = get_cursor_pos()
            # Wait for mouse button release so focus activation completes cleanly.
            while is_key_pressed(VK_LBUTTON):
                if stop_event.is_set() or is_key_pressed(VK_ESCAPE):
                    return ClickOutcome.CANCELLED
                time.sleep(poll_sec)

            if is_point_inside_window(app_hwnd, pt):
                # Click landed inside our own window (e.g. Cancel button or editor).
                continue

            time.sleep(focus_settle_sec)
            wait_modifiers_released(timeout=0.75)
            return ClickOutcome.EXTERNAL_CLICK

        time.sleep(poll_sec)

    return ClickOutcome.CANCELLED


def build_delay_schedule(
    text: str,
    wpm: float = 20.0,
    human_cadence: bool = True,
    rng: Optional[random.Random] = None,
) -> list[float]:
    """Compute per-character post-keystroke delays (in seconds) targeting `wpm`.

    Uses standard 5 chars/word (20 WPM = 0.60s average per character). When
    `human_cadence` is enabled, varies keystroke intervals naturally and adds
    randomized pauses at spaces, punctuation, newlines, and occasional breaks.
    """
    n = len(text)
    if n <= 1:
        return [0.0] * n

    target_avg = 60.0 / (max(1.0, float(wpm)) * 5.0)
    if not human_cadence:
        return [target_avg] * (n - 1) + [0.0]

    rand = rng or random.Random()
    delays: list[float] = []
    prev_ch = ""

    for i, ch in enumerate(text[:-1]):
        # Base human inter-key interval (~0.35s avg at 20 WPM before pauses)
        base = target_avg * 0.58 * rand.triangular(0.45, 1.45, 0.9)

        if ch == prev_ch and ch.isalpha():
            base *= 0.65
        elif ch.isupper() or (not ch.isalnum() and ch not in " \n\t"):
            base *= 1.22

        extra = 0.0
        if ch == " ":
            extra += target_avg * rand.uniform(0.45, 1.45)
            if i > 3 and rand.random() < 0.04:
                extra += target_avg * rand.uniform(2.0, 4.5)
        elif ch in ",;:":
            extra += target_avg * rand.uniform(0.9, 2.1)
        elif ch in ".!?\n":
            extra += target_avg * rand.uniform(1.6, 3.6)
            if i > 3 and rand.random() < 0.12:
                extra += target_avg * rand.uniform(1.5, 3.5)

        delays.append(max(0.02, base + extra))
        prev_ch = ch

    delays.append(0.0)

    # Keep multi-character passages centered near the target WPM while preserving variance.
    if n >= 10:
        total_time = sum(delays[:-1])
        expected_total = target_avg * (n - 1)
        if total_time > 0:
            scale = max(0.65, min(1.45, expected_total / total_time))
            delays = [d * scale for d in delays[:-1]] + [0.0]

    return delays


def type_text(
    text: str,
    stop_event: threading.Event,
    char_delay_sec: Optional[float] = None,
    wpm: float = 20.0,
    human_cadence: bool = True,
    rng: Optional[random.Random] = None,
    shift_enter: bool = False,
    on_progress: Optional[Callable[[int, int], None]] = None,
) -> tuple[int, bool]:
    """Type `text` via SendInput until finished or cancelled.

    Returns (chars_typed, completed).
    """
    normalized = normalize_text(text)
    total = len(normalized)
    typed = 0

    if char_delay_sec is not None:
        delays = [max(0.0, float(char_delay_sec))] * max(0, total - 1) + ([0.0] if total else [])
    else:
        delays = build_delay_schedule(
            normalized, wpm=wpm, human_cadence=human_cadence, rng=rng
        )

    for idx, ch in enumerate(normalized):
        if stop_event.is_set() or is_key_pressed(VK_ESCAPE):
            return typed, False

        events = build_char_inputs(ch, shift_enter=shift_enter)
        send_inputs(events)
        typed += 1

        if on_progress is not None:
            on_progress(typed, total)

        delay = delays[idx]
        if delay > 0 and typed < total:
            # Sleep in small chunks so Stop/Esc remains responsive even during pauses.
            end_time = time.monotonic() + delay
            while time.monotonic() < end_time:
                if stop_event.is_set() or is_key_pressed(VK_ESCAPE):
                    return typed, False
                time.sleep(min(0.02, max(0.0, end_time - time.monotonic())))

    return typed, True


class GlobalHotkeyListener:
    """Listens for Ctrl+Alt+K on a background Win32 message thread."""

    HOTKEY_ID = 1

    def __init__(self, on_trigger: Callable[[], None]) -> None:
        self._on_trigger = on_trigger
        self._thread: Optional[threading.Thread] = None
        self._thread_id: Optional[int] = None
        self._ready = threading.Event()
        self._registered = False

    @property
    def is_running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self) -> bool:
        if self.is_running:
            return self._registered
        self._ready.clear()
        self._registered = False
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        self._ready.wait(timeout=2.0)
        return self._registered

    def stop(self) -> None:
        tid = self._thread_id
        if tid is not None:
            user32.PostThreadMessageW(tid, WM_QUIT, 0, 0)
        if self._thread is not None:
            self._thread.join(timeout=1.5)
        self._thread = None
        self._thread_id = None
        self._registered = False

    def _run(self) -> None:
        self._thread_id = kernel32.GetCurrentThreadId()
        # Force Win32 message queue creation before RegisterHotKey/PostThreadMessage.
        msg = wintypes.MSG()
        user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, 0)
        mods = MOD_CONTROL | MOD_ALT | MOD_NOREPEAT
        self._registered = bool(user32.RegisterHotKey(None, self.HOTKEY_ID, mods, ord("K")))
        self._ready.set()
        if not self._registered:
            self._thread_id = None
            return

        try:
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                if msg.message == WM_HOTKEY and msg.wParam == self.HOTKEY_ID:
                    try:
                        self._on_trigger()
                    except Exception:
                        pass
        finally:
            user32.UnregisterHotKey(None, self.HOTKEY_ID)
            self._thread_id = None
