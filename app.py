"""Mini Keyboard Typer GUI application."""

from __future__ import annotations

import ctypes
from pathlib import Path
import threading
import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
from typing import Optional

from win_input import (
    GA_ROOT,
    ClickOutcome,
    GlobalHotkeyListener,
    normalize_text,
    type_text,
    user32,
    wait_for_external_click,
)


def enable_dpi_awareness() -> None:
    """Keep Tkinter crisp and Win32 coordinates aligned on high-DPI displays."""
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            user32.SetProcessDPIAware()
        except Exception:
            pass


class MiniTyperApp:
    """Desktop app for pasting, editing, and click-to-type via OS keystrokes."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Mini Keyboard Typer")
        self.root.geometry("560x430")
        self.root.minsize(440, 340)
        self._apply_window_icon()

        self._stop_event = threading.Event()
        self._worker: Optional[threading.Thread] = None
        self._is_busy = False

        self.always_on_top_var = tk.BooleanVar(value=False)
        self.hotkey_enabled_var = tk.BooleanVar(value=True)
        self.shift_enter_var = tk.BooleanVar(value=False)
        self.human_cadence_var = tk.BooleanVar(value=True)
        self.wpm_var = tk.IntVar(value=20)
        self.status_var = tk.StringVar(
            value="Ready. Paste or edit text below, then click Type."
        )
        self.count_var = tk.StringVar(value="0 chars | 0 lines")

        self._hotkey_listener = GlobalHotkeyListener(
            on_trigger=lambda: self.root.after(0, self.toggle_window)
        )

        self._build_ui()
        self._bind_events()
        self._apply_always_on_top()
        self._apply_hotkey_setting()
        self._update_counts()

    def _apply_window_icon(self) -> None:
        """Apply the clipboard-to-keyboard window/taskbar icon when available."""
        icon_path = Path(__file__).resolve().parent / "assets" / "app-icon.ico"
        if icon_path.is_file():
            try:
                self.root.iconbitmap(default=str(icon_path))
            except tk.TclError:
                pass

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, padding=12)
        outer.pack(fill=tk.BOTH, expand=True)

        # Top toolbar
        toolbar = ttk.Frame(outer)
        toolbar.pack(fill=tk.X, pady=(0, 8))

        self.paste_btn = ttk.Button(
            toolbar, text="Paste Clipboard", command=self.load_from_clipboard
        )
        self.paste_btn.pack(side=tk.LEFT)

        self.clear_btn = ttk.Button(toolbar, text="Clear", command=self.clear_text)
        self.clear_btn.pack(side=tk.LEFT, padx=(6, 0))

        self.count_label = ttk.Label(toolbar, textvariable=self.count_var)
        self.count_label.pack(side=tk.RIGHT)

        # Editable text preview area
        editor_label = ttk.Label(
            outer, text="Text to type (paste & edit freely):"
        )
        editor_label.pack(anchor=tk.W, pady=(0, 4))

        self.text_box = ScrolledText(
            outer,
            wrap=tk.WORD,
            undo=True,
            font=("Consolas", 10),
            height=12,
        )
        self.text_box.pack(fill=tk.BOTH, expand=True)

        # Options rows
        typing_opts = ttk.Frame(outer)
        typing_opts.pack(fill=tk.X, pady=(10, 4))

        ttk.Label(typing_opts, text="Speed (WPM):").pack(side=tk.LEFT)
        self.wpm_spin = ttk.Spinbox(
            typing_opts,
            from_=5,
            to=150,
            increment=5,
            textvariable=self.wpm_var,
            width=5,
            command=self._update_counts,
        )
        self.wpm_spin.pack(side=tk.LEFT, padx=(4, 14))

        self.human_cadence_chk = ttk.Checkbutton(
            typing_opts,
            text="Human pauses & rhythm",
            variable=self.human_cadence_var,
        )
        self.human_cadence_chk.pack(side=tk.LEFT, padx=(0, 14))

        self.shift_enter_chk = ttk.Checkbutton(
            typing_opts,
            text="Shift+Enter for newlines",
            variable=self.shift_enter_var,
        )
        self.shift_enter_chk.pack(side=tk.LEFT)

        window_opts = ttk.Frame(outer)
        window_opts.pack(fill=tk.X, pady=(0, 8))

        self.topmost_chk = ttk.Checkbutton(
            window_opts,
            text="Keep on top",
            variable=self.always_on_top_var,
            command=self._apply_always_on_top,
        )
        self.topmost_chk.pack(side=tk.LEFT, padx=(0, 14))

        self.hotkey_chk = ttk.Checkbutton(
            window_opts,
            text="Toggle hotkey (Ctrl+Alt+K)",
            variable=self.hotkey_enabled_var,
            command=self._apply_hotkey_setting,
        )
        self.hotkey_chk.pack(side=tk.LEFT)

        # Action row
        actions = ttk.Frame(outer)
        actions.pack(fill=tk.X, pady=(4, 6))

        self.type_btn = ttk.Button(
            actions, text="Type (Click Outside Window)", command=self.on_type_or_cancel
        )
        self.type_btn.pack(side=tk.LEFT)

        self.hide_btn = ttk.Button(
            actions, text="Minimize", command=self.hide_window
        )
        self.hide_btn.pack(side=tk.RIGHT)

        # Status bar
        status_frame = ttk.Frame(outer)
        status_frame.pack(fill=tk.X, pady=(2, 0))
        self.status_label = ttk.Label(
            status_frame,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W,
            padding=(6, 4),
        )
        self.status_label.pack(fill=tk.X)

    def _bind_events(self) -> None:
        self.text_box.bind("<<Modified>>", self._on_text_modified)
        self.text_box.bind("<Control-a>", self._select_all)
        self.text_box.bind("<Control-A>", self._select_all)
        self.wpm_var.trace_add("write", lambda *_: self._update_counts())
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def _select_all(self, _event: tk.Event) -> str:
        self.text_box.tag_add(tk.SEL, "1.0", "end-1c")
        self.text_box.mark_set(tk.INSERT, "end-1c")
        self.text_box.see(tk.INSERT)
        return "break"

    def _on_text_modified(self, _event: tk.Event) -> None:
        if self.text_box.edit_modified():
            self.text_box.edit_modified(False)
            self._update_counts()

    def _update_counts(self) -> None:
        content = self.text_box.get("1.0", "end-1c")
        chars = len(content)
        lines = 0 if chars == 0 else content.count("\n") + 1
        try:
            wpm = max(5, min(150, int(self.wpm_var.get())))
        except (tk.TclError, ValueError):
            wpm = 20
        if chars <= 1:
            self.count_var.set(f"{chars} chars | {lines} lines")
        else:
            est_sec = int(round((chars - 1) * (60.0 / (wpm * 5.0))))
            mins, secs = divmod(est_sec, 60)
            eta = f"{mins}m {secs}s" if mins else f"{secs}s"
            self.count_var.set(f"{chars} chars | {lines} lines | ~{eta} @ {wpm} WPM")

    def _apply_always_on_top(self) -> None:
        self.root.attributes("-topmost", bool(self.always_on_top_var.get()))

    def _apply_hotkey_setting(self) -> None:
        if self.hotkey_enabled_var.get():
            ok = self._hotkey_listener.start()
            if not ok:
                self.hotkey_enabled_var.set(False)
                self.status_var.set(
                    "Could not register Ctrl+Alt+K (already in use by another app)."
                )
        else:
            self._hotkey_listener.stop()

    def _get_app_hwnd(self) -> int:
        inner_hwnd = self.root.winfo_id()
        root_hwnd = user32.GetAncestor(inner_hwnd, GA_ROOT)
        return int(root_hwnd or inner_hwnd)

    def _set_busy(self, busy: bool) -> None:
        self._is_busy = busy
        state = tk.DISABLED if busy else tk.NORMAL
        self.paste_btn.configure(state=state)
        self.clear_btn.configure(state=state)
        self.text_box.configure(state=state)
        self.wpm_spin.configure(state=state)
        self.human_cadence_chk.configure(state=state)
        self.shift_enter_chk.configure(state=state)
        if busy:
            self.type_btn.configure(text="Cancel / Stop (Esc)")
        else:
            self.type_btn.configure(text="Type (Click Outside Window)")

    def load_from_clipboard(self) -> None:
        if self._is_busy:
            return
        try:
            clip = self.root.clipboard_get()
        except tk.TclError:
            self.status_var.set("Clipboard is empty or does not contain text.")
            return

        self.text_box.delete("1.0", tk.END)
        self.text_box.insert("1.0", normalize_text(clip))
        self.text_box.focus_set()
        self._update_counts()
        self.status_var.set("Clipboard pasted. Review or edit, then click Type.")

    def clear_text(self) -> None:
        if self._is_busy:
            return
        self.text_box.delete("1.0", tk.END)
        self._update_counts()
        self.status_var.set("Cleared.")

    def hide_window(self) -> None:
        self.root.iconify()

    def toggle_window(self) -> None:
        """Bring the window forward if hidden/backgrounded, or minimize if focused."""
        state = self.root.state()
        is_foreground = (
            state == "normal"
            and user32.GetForegroundWindow() == self._get_app_hwnd()
        )
        if is_foreground:
            self.root.iconify()
            return

        self.root.deiconify()
        self.root.lift()
        # Briefly pulse topmost so Windows brings it above the active browser window.
        self.root.attributes("-topmost", True)
        self.root.after(50, self._apply_always_on_top)
        self.root.focus_force()
        self.text_box.focus_set()

    def on_type_or_cancel(self) -> None:
        if self._is_busy:
            self._stop_event.set()
            self.status_var.set("Cancelling...")
            return

        text = self.text_box.get("1.0", "end-1c")
        if not text:
            self.status_var.set("Nothing to type. Paste or enter text first.")
            return

        try:
            wpm = max(5, min(150, int(self.wpm_var.get())))
        except (tk.TclError, ValueError):
            wpm = 20
            self.wpm_var.set(wpm)

        human_cadence = bool(self.human_cadence_var.get())
        shift_enter = bool(self.shift_enter_var.get())
        app_hwnd = self._get_app_hwnd()

        self._stop_event.clear()
        self._set_busy(True)
        self.status_var.set(
            "Armed: click anywhere OUTSIDE this window to type (Esc to cancel)."
        )

        self._worker = threading.Thread(
            target=self._arm_and_type_worker,
            args=(app_hwnd, text, wpm, human_cadence, shift_enter),
            daemon=True,
        )
        self._worker.start()

    def _arm_and_type_worker(
        self,
        app_hwnd: int,
        text: str,
        wpm: int,
        human_cadence: bool,
        shift_enter: bool,
    ) -> None:
        try:
            outcome = wait_for_external_click(app_hwnd, self._stop_event)
            if outcome == ClickOutcome.CANCELLED:
                self.root.after(
                    0, self._finish_worker, "Cancelled before typing."
                )
                return

            total = len(normalize_text(text))
            self.root.after(
                0,
                lambda: self.status_var.set(
                    f"Typing 0 / {total} chars @ ~{wpm} WPM... (Press Esc to stop)"
                ),
            )

            def on_progress(typed: int, total_chars: int) -> None:
                self.root.after(
                    0,
                    lambda t=typed, n=total_chars: self.status_var.set(
                        f"Typing {t} / {n} chars @ ~{wpm} WPM... (Press Esc to stop)"
                    ),
                )

            typed, completed = type_text(
                text=text,
                stop_event=self._stop_event,
                wpm=wpm,
                human_cadence=human_cadence,
                shift_enter=shift_enter,
                on_progress=on_progress,
            )
            if completed:
                msg = f"Done: typed {typed} characters and cleared."
            else:
                msg = f"Stopped after {typed} / {total} characters."
            self.root.after(0, self._finish_worker, msg, completed)
        except Exception as exc:
            self.root.after(0, self._finish_worker, f"Error: {exc}")

    def _finish_worker(
        self, status_message: str, clear_editor: bool = False
    ) -> None:
        self._set_busy(False)
        if clear_editor:
            self.text_box.delete("1.0", tk.END)
            self._update_counts()
        self.status_var.set(status_message)

    def on_close(self) -> None:
        self._stop_event.set()
        self._hotkey_listener.stop()
        self.root.destroy()


def main() -> None:
    enable_dpi_awareness()
    root = tk.Tk()
    MiniTyperApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
