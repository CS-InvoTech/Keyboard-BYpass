<div align="center">

<img src="assets/app-icon.png" alt="Mini Keyboard Typer Logo — clipboard connected to a keyboard" width="96" />

# ⌨️ Mini Keyboard Typer

**A friendly little Windows helper that takes your copied text and types it out for you — key by key, just like real fingers!**

![Windows](https://img.shields.io/badge/OS-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9%2B%20(Tested%203.12)-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-2EA44F?style=for-the-badge)
![Tests](https://img.shields.io/badge/Unit%20Tests-10%20Passing-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

<br />

<img src="assets/hero-banner.jpg" alt="Mini Keyboard Typer — friendly robot typing clipboard text onto a keyboard into a browser box" width="820" />

</div>

---

## 📖 Table of Contents

1. [🌟 What Does This App Do? (Explain Like I'm 5)](#-what-does-this-app-do-explain-like-im-5)
2. [🚀 How to Start & Use It (Step-by-Step)](#-how-to-start--use-it-step-by-step)
3. [🖼️ Picture Map of Every Button & Box on Screen](#️-picture-map-of-every-button--box-on-screen)
4. [🎛️ What Every Control Does](#-what-every-control-does)
5. [🧠 How the Magic Works Inside (Illustrated Diagrams)](#-how-the-magic-works-inside-illustrated-diagrams)
6. [📂 What Every File in This Repo Does](#-what-every-file-in-this-repo-does)
7. [🔍 Complete Guide to Every Working Function & Class](#-complete-guide-to-every-working-function--class)
   - [`app.py` — The Window & Buttons](#1-apppy--the-window--buttons)
   - [`win_input.py` — The Invisible Keyboard & Mouse Watcher](#2-win_inputpy--the-invisible-keyboard--mouse-watcher)
   - [`run.bat` & `create_shortcut.bat` — The Silent Shortcut Launchers](#3-runbat--create_shortcutbat--the-silent-shortcut-launchers)
   - [`test_typer.py` — The Safety Checkers](#4-test_typerpy--the-safety-checkers)
8. [🧪 Running the Tests](#-running-the-tests)
9. [💡 Troubleshooting & Tips](#-troubleshooting--tips)
10. [📄 License](#-license)

---

## 🌟 What Does This App Do? (Explain Like I'm 5)

Imagine you wrote a big story or copied some notes, and you want to put them into a box on a website or another program — **except**:
- Maybe that website says *"No pasting allowed!"* 🚫📋
- Or maybe you want the words to appear **one letter at a time**, at a calm, human-looking speed, instead of popping in all at once.

**Mini Keyboard Typer** is like a tiny, polite robot friend sitting on your desk:

1. 📝 **You hand it your words** (by pasting or typing into its notebook).
2. 🎛️ **You tell it how fast to type** (slow and thoughtful, or super speedy — and whether to pause like a real person).
3. 👉 **You point to where you want the words to go** (you click inside *any* other app or browser box).
4. ⌨️ **The robot taps the imaginary keyboard for you**, letter by letter — even **emojis** 🚀, **tabs**, and **new lines**!
5. 🛑 **Change your mind?** Hit `Esc` at any moment and the robot freezes right away!

> **Bonus magic:** It uses **zero extra downloads** (`pip install` is not needed!). Everything runs using only the tools that already come inside Python and Windows.

---

## 🚀 How to Start & Use It (Step-by-Step)

### Step 1: Open the App

Make sure you have **Windows** and **Python 3.9+** installed (tested on Python 3.12).

- **Easy way (no black terminal box):** Double-click **`run.bat`** — or double-click **`create_shortcut.bat`** once to create a **`Mini Keyboard Typer.lnk`** shortcut with our clipboard-to-keyboard logo!
  *(Note: Windows doesn't let plain `.bat` files store a custom picture inside themselves, so `create_shortcut.bat` makes a standard Windows shortcut pointing to `run.bat` with `assets/app-icon.ico`.)*
- **Terminal way:** Open PowerShell or Command Prompt in this folder and run:
  ```powershell
  python app.py
  ```

### Step 2: Put Your Words in the Notebook

- Click **`Paste Clipboard`** (or click in the white box and press `Ctrl+V`).
- Edit any typos right inside the box.
- Look at the top-right corner — it counts your **characters**, **lines**, and guesses **how many seconds** it will take to type!

### Step 3: Pick Your Options (Optional)

- **Speed (WPM):** Starts at **20 WPM** (gentle human speed). Spin it anywhere from **5** (super slow) to **150** (super fast).
- **Human pauses & rhythm:** Leave checked (`✔`) if you want natural tiny pauses at spaces, commas, periods, and new lines. Uncheck for robotic, evenly spaced typing.
- **Shift+Enter for newlines:** Check (`✔`) this if you are typing into a chat box (like Slack/Discord/web forms) where pressing plain `Enter` sends the message early!

### Step 4: Arm & Click Where You Want to Type

1. Click **`Type (Click Outside Window)`**.
2. The status bar at the bottom turns into a waiter:
   > *"Armed: click anywhere OUTSIDE this window to type (Esc to cancel)."*
3. Now click inside **any other window** (Chrome, Edge, Notepad, Word, a form field, etc.).
   - *Don't worry if you accidentally click inside Mini Keyboard Typer itself — it ignores clicks on itself!*
4. Let go of the mouse button. After a tiny 0.15-second settle pause (and waiting for any held `Ctrl`/`Alt`/`Shift`/`Win` keys to be let go), your text begins typing right at your blinking cursor!

### Step 5: Finish or Stop Early

- ✅ **If it finishes everything:** The notebook clears itself automatically so it's tidy for next time, and the status bar says *"Done: typed X characters and cleared."*
- 🛑 **If you press `Esc` or click `Cancel / Stop (Esc)`:** Typing stops immediately, and **your text stays in the box** so you don't lose anything!
- 🪄 **Need to hide or summon the window anytime?** Press **`Ctrl + Alt + K`** anywhere in Windows!

---

## 🖼️ Picture Map of Every Button & Box on Screen

Here is what the **Mini Keyboard Typer** window (`560×430` pixels, resizable down to `440×340`) looks like and what every single piece on screen is called:

```text
+-------------------------------------------------------------------+
|  Mini Keyboard Typer                                    [_][□][X] |
+-------------------------------------------------------------------+
|  [ Paste Clipboard ]  [ Clear ]     24 chars | 2 lines | ~1s @ 20 |
|                                                                   |
|  Text to type (paste & edit freely):                              |
|  +-----------------------------------------------------------+ ^  |
|  | Hello world!                                              | |  |
|  | Ready to type whenever you click outside.                 | |  |
|  |                                                           | |  |
|  |                                                           | v  |
|  +-----------------------------------------------------------+    |
|                                                                   |
|  Speed (WPM): [ 20 ^v ]  [x] Human pauses & rhythm                |
|                          [ ] Shift+Enter for newlines             |
|  [ ] Keep on top         [x] Toggle hotkey (Ctrl+Alt+K)           |
|                                                                   |
|  [ Type (Click Outside Window) ]                     [ Minimize ] |
|                                                                   |
|  +-----------------------------------------------------------+    |
|  | Ready. Paste or edit text below, then click Type.         |    |
|  +-----------------------------------------------------------+    |
+-------------------------------------------------------------------+
```

---

## 🎛️ What Every Control Does

| On-Screen Control | Default | ELI5: What Does It Do? | Code Behind It |
| :--- | :---: | :--- | :--- |
| **`Paste Clipboard`** button | Enabled | Grabs whatever text you last copied (`Ctrl+C`), cleans up line breaks, puts it in the white box, and updates the word count. If your clipboard has a picture or is empty, it politely tells you! | `MiniTyperApp.load_from_clipboard()` |
| **`Clear`** button | Enabled | Erases everything in the white box so you have a fresh page. | `MiniTyperApp.clear_text()` |
| **Counter & ETA label** | `0 chars \| 0 lines` | Counts every letter and line in real time. Once you have 2+ characters, it also tells you roughly how long typing will take (like `~12s @ 20 WPM`). | `MiniTyperApp._update_counts()` |
| **Big Text Box** | Empty | Your scratchpad! Paste, type, delete, undo (`Ctrl+Z`), or select everything (`Ctrl+A`). Locked while the robot is busy typing so you can't bump it mid-sentence. | `self.text_box` (`ScrolledText`), `_select_all()`, `_on_text_modified()` |
| **`Speed (WPM)`** picker | `20` (`5`–`150`) | Sets how many "Words Per Minute" (where 1 word = 5 characters) the robot aims for. `20 WPM` is about 0.60 seconds per character on average. | `self.wpm_spin` / `self.wpm_var` |
| **`Human pauses & rhythm`** | `✔` On | **On:** Types like a real person — faster on double letters (`ll`), slightly slower on capitals/symbols, brief breath at spaces/commas, longer pause at periods/newlines, plus tiny random thinking breaks! **Off:** Steady metronome speed. | `self.human_cadence_chk` -> `build_delay_schedule()` |
| **`Shift+Enter for newlines`** | `☐` Off | **Off:** Hits the normal `Enter` key at every new line. **On:** Holds `Shift` + `Enter` at every new line so chat boxes make a new line instead of sending early! | `self.shift_enter_chk` -> `build_char_inputs()` |
| **`Keep on top`** | `☐` Off | Pins the Mini Keyboard Typer window so it floats on top of every other window like a sticky note. | `self.topmost_chk` -> `_apply_always_on_top()` |
| **`Toggle hotkey (Ctrl+Alt+K)`** | `✔` On | Lets you press `Ctrl + Alt + K` anywhere on Windows to pop the window to the front or tuck it away to the taskbar. If another app already owns `Ctrl+Alt+K`, it unchecks itself and warns you. | `self.hotkey_chk` -> `_apply_hotkey_setting()` -> `GlobalHotkeyListener` |
| **`Type (Click Outside Window)`** | Enabled | Arms the robot! While armed or typing, this button changes its name to **`Cancel / Stop (Esc)`** so you can click it to stop anytime. | `self.type_btn` -> `on_type_or_cancel()` |
| **`Minimize`** button | Enabled | Sends the window down to the Windows taskbar (`iconify`) to get out of your way. | `self.hide_btn` -> `hide_window()` |
| **Status Bar** (bottom) | `"Ready..."` | A friendly chalkboard telling you what the robot is doing right now: *Ready*, *Armed*, *Typing 12 / 50 chars...*, *Done*, *Stopped*, or *Cancelled*. | `self.status_label` / `self.status_var` |

---

## 🧠 How the Magic Works Inside (Illustrated Diagrams)

### 1. How the Whole App Fits Together

```mermaid
flowchart LR
    User(["🧒 You"]) -->|Double-click| Bat["run.bat<br/>(Silent Launcher)"]
    Bat -->|Runs| App["app.py<br/>(MiniTyperApp Window)"]
    User -->|Clicks & types in GUI| App
    User -->|Presses Ctrl+Alt+K anywhere| Hotkey["GlobalHotkeyListener<br/>(Background Ear)"]
    Hotkey -->|Wakes up / hides| App
    App -->|Starts background worker| Worker["Click Watcher & Typer<br/>(win_input.py)"]
    Worker -->|Polls mouse & Esc| Mouse["Windows Cursor & Keys<br/>(GetCursorPos / GetAsyncKeyState)"]
    Worker -->|Sends fake keystrokes| Send["Windows SendInput API"]
    Send -->|Letters appear in| Target["🌐 Any Browser or App"]
```

### 2. What Happens When You Click "Type" (Step-by-Step Timeline)

```mermaid
sequenceDiagram
    actor You
    participant GUI as app.py (Window)
    participant Worker as Background Thread
    participant Win as Windows OS (user32.dll)
    participant Target as Target App / Browser

    You->>GUI: Click "Type (Click Outside Window)"
    GUI->>GUI: Lock buttons, change label to "Cancel / Stop (Esc)"
    GUI->>Worker: Start _arm_and_type_worker()

    loop Every 0.015s until external click or Esc
        Worker->>Win: Is Esc pressed? Is Left Mouse Button clicked?
        alt Clicked INSIDE our own window
            Worker-->>Worker: Ignore it and keep waiting
        else Clicked OUTSIDE our window
            Win-->>Worker: Mouse released on Target!
        end
    end

    Worker->>Worker: Wait 0.15s for focus + wait_modifiers_released()
    Worker->>Worker: build_delay_schedule() (human or steady rhythm)

    loop For each character in text
        Worker->>Win: Check stop_event or Esc key
        Worker->>Win: SendInput(KEYEVENTF_UNICODE / VK_RETURN / VK_TAB)
        Win->>Target: Key press & release delivered!
        Worker-->>GUI: Update "Typing X / Y chars..." via root.after()
        Worker->>Worker: Sleep in tiny <=0.02s slices (stays responsive to Esc!)
    end

    Worker-->>GUI: _finish_worker(clear_editor=True if completed)
    GUI->>GUI: Unlock buttons & update status bar
```

### 3. How `human_cadence` Makes Typing Feel Human

Instead of ticking like a wall clock (`0.60s, 0.60s, 0.60s...`), `build_delay_schedule()` treats each character differently:

```text
  Normal letter ('a')   -->  short natural bounce (triangular random curve)
  Repeated letter ('ll')-->  35% FASTER (two taps on the same finger!)
  Capital / Symbol ('@')-->  22% SLOWER (reaching for Shift / tricky key)
  Space (' ')           -->  small word break (+ 4% chance of a thinking pause!)
  Comma / Colon (',;:') -->  medium breath pause
  Sentence end ('.!?\n')-->  longer pause (+ 12% chance of a paragraph breath!)
  Passage >= 10 chars   -->  gently scaled so your overall speed still hits ~WPM!
```

---

## 📂 What Every File in This Repo Does

```text
D:\PROJECTS\keyboard\
├── assets/
│   ├── app-icon.ico      # Multi-size Windows icon (clipboard connected to keyboard)
│   ├── app-icon.png      # Transparent PNG version of the app logo
│   └── hero-banner.jpg   # Illustrated banner shown at the top of this README
├── app.py                # The graphical window, buttons, settings, and worker thread
├── win_input.py          # Talks directly to Windows (SendInput, mouse clicks, Ctrl+Alt+K)
├── run.bat               # Double-click launcher (runs quietly with pythonw if available)
├── create_shortcut.bat   # Creates a Windows shortcut (.lnk) for run.bat with app-icon.ico
├── test_typer.py         # 10 automated unit tests that verify everything works safely
└── README.md             # This illustrated guide!
```

---

## 🔍 Complete Guide to Every Working Function & Class

Below is **every single class, function, method, and structure** in the codebase — explained simply first, followed by the exact technical details.

---

### 1. `app.py` — The Window & Buttons

#### Top-Level Functions

- **`enable_dpi_awareness()`**
  - *5-year-old version:* Puts glasses on the app so text isn't blurry on sharp screens, and so the app agrees with Windows about *where* on the screen your mouse clicked.
  - *How it works:* Calls `ctypes.windll.shcore.SetProcessDpiAwareness(1)`, falling back to `user32.SetProcessDPIAware()` if needed, silently ignoring unsupported older environments.
- **`main()`**
  - *5-year-old version:* Turns the lights on, builds the toy box, and keeps the app awake waiting for your clicks.
  - *How it works:* Calls `enable_dpi_awareness()`, creates the root `tk.Tk()` window, initializes `MiniTyperApp(root)`, and enters `root.mainloop()`.

#### `class MiniTyperApp`

The main window controller (`"Mini Keyboard Typer"`, `560x430`, minimum `440x340`).

| Method | 5-Year-Old Explanation | Exact Technical Behavior |
| :--- | :--- | :--- |
| `__init__(root)` | Sets up the robot's memory, switches, and ears, then paints the window. | Initializes `_stop_event`, `_worker`, `_is_busy`, Tk variables (`always_on_top_var=False`, `hotkey_enabled_var=True`, `shift_enter_var=False`, `human_cadence_var=True`, `wpm_var=20`, `status_var`, `count_var`), creates `GlobalHotkeyListener`, calls `_apply_window_icon()`, then calls `_build_ui`, `_bind_events`, `_apply_always_on_top`, `_apply_hotkey_setting`, and `_update_counts`. |
| `_apply_window_icon()` | Puts the clipboard-to-keyboard sticker on the top corner of the window and taskbar! | Looks for `assets/app-icon.ico` beside `app.py` and applies it with `self.root.iconbitmap(default=str(icon_path))` (ignoring `tk.TclError` if unavailable). |
| `_build_ui()` | Places every button, text box, checkbox, and the bottom status bar onto the screen. | Builds the Tkinter/ttk layout: top toolbar (`Paste Clipboard`, `Clear`, `count_label`), `ScrolledText` (`wrap=WORD`, `undo=True`, `Consolas 10`), typing options (`wpm_spin` 5–150 step 5, `human_cadence_chk`, `shift_enter_chk`), window options (`topmost_chk`, `hotkey_chk`), actions (`type_btn`, `hide_btn`), and sunken `status_label`. |
| `_bind_events()` | Connects keyboard shortcuts and live listeners so the app notices when you type or close it. | Binds `<<Modified>>` to `_on_text_modified`, `<Control-a>` / `<Control-A>` to `_select_all`, traces `wpm_var` writes to `_update_counts()`, and hooks `WM_DELETE_WINDOW` to `on_close`. |
| `_select_all(_event)` | Pressing `Ctrl+A` highlights every single letter in the box. | Adds `tk.SEL` tag from `"1.0"` to `"end-1c"`, moves insert cursor to the end, scrolls to it, and returns `"break"` to stop default Tk class bindings. |
| `_on_text_modified(_event)` | Notices whenever you add or delete a letter so the character counter updates right away. | Checks `edit_modified()`, clears the flag with `edit_modified(False)`, and calls `_update_counts()`. |
| `_update_counts()` | Counts letters and lines, and guesses how many seconds typing will take. | Reads `text_box` text, counts `chars` and `lines`, clamps `wpm` to `[5, 150]` (default `20`), and sets `count_var` (`"X chars \| Y lines"` or with `~ETA @ WPM` using `(chars - 1) * (60.0 / (wpm * 5.0))`). |
| `_apply_always_on_top()` | Turns the sticky-note floating pin on or off. | Sets `self.root.attributes("-topmost", bool(self.always_on_top_var.get()))`. |
| `_apply_hotkey_setting()` | Turns the global `Ctrl+Alt+K` ear on or off. | Starts or stops `self._hotkey_listener`. If `start()` returns `False` (another app owns `Ctrl+Alt+K`), unchecks `hotkey_enabled_var` and displays a warning in `status_var`. |
| `_get_app_hwnd()` | Finds Windows' secret ID badge number for our window so we know if a click landed inside us. | Gets `winfo_id()` and calls `user32.GetAncestor(inner_hwnd, GA_ROOT)` to return the top-level window `HWND`. |
| `_set_busy(busy)` | Locks the crayons while the robot is busy typing, and flips the big Type button into a Stop button. | Sets `_is_busy`, toggles `paste_btn`, `clear_btn`, `text_box`, `wpm_spin`, `human_cadence_chk`, and `shift_enter_chk` between `DISABLED` and `NORMAL`, and switches `type_btn` text between `"Cancel / Stop (Esc)"` and `"Type (Click Outside Window)"`. |
| `load_from_clipboard()` | Copies text from Windows' clipboard pocket into our box. | Ignored if `_is_busy`. Calls `clipboard_get()` (handles `tk.TclError` gracefully), clears `text_box`, inserts `normalize_text(clip)`, focuses `text_box`, updates counts and status. |
| `clear_text()` | Wipes the notebook clean. | Ignored if `_is_busy`. Deletes `"1.0"` to `tk.END`, refreshes counts, sets status to `"Cleared."`. |
| `hide_window()` | Tucks the window down into the taskbar. | Calls `self.root.iconify()`. |
| `toggle_window()` | Like peek-a-boo: if the window is already in front of you, it hides; if it's hidden or behind your browser, it jumps to the front! | Checks if `state == "normal"` and `GetForegroundWindow() == _get_app_hwnd()`. If foreground, calls `iconify()`. Otherwise calls `deiconify()`, `lift()`, temporarily sets `-topmost` for 50ms (`after(50, _apply_always_on_top)`) to beat Windows focus-stealing rules, and focuses `text_box`. |
| `on_type_or_cancel()` | Either tells the robot *"Start watching for my click!"* OR tells a busy robot *"STOP RIGHT NOW!"* | If `_is_busy`, sets `_stop_event` and updates status to `"Cancelling..."`. Otherwise validates non-empty text and `wpm` (`[5, 150]`), clears `_stop_event`, calls `_set_busy(True)`, updates status to `"Armed..."`, and spawns daemon thread `_arm_and_type_worker`. |
| `_arm_and_type_worker(...)` | The background worker bee! Waits for your outside click, types every letter, and sends progress notes back to the window safely. | Calls `wait_for_external_click()`. If `CANCELLED`, schedules `_finish_worker("Cancelled before typing.")`. Otherwise runs `type_text()` with an `on_progress` callback posting status updates via `root.after(0, ...)`, then schedules `_finish_worker(msg, clear_editor=completed)`. Catches exceptions and displays them in the status bar. |
| `_finish_worker(status_message, clear_editor=False)` | Unlocks the buttons when done, clears the box *only* if everything finished typing, and shows the final note. | Calls `_set_busy(False)`. If `clear_editor` is `True`, deletes `text_box` contents and updates counts. Sets `status_var`. |
| `on_close()` | Politely tells any running worker to stop, turns off the global hotkey ear, and closes the window. | Sets `_stop_event`, calls `_hotkey_listener.stop()`, and destroys `self.root`. |

---

### 2. `win_input.py` — The Invisible Keyboard & Mouse Watcher

This file uses Python's built-in `ctypes` library to talk directly to Windows (`user32.dll` and `kernel32.dll`).

#### Win32 Structures & Constants

- **`MOUSEINPUT`, `KEYBDINPUT`, `HARDWAREINPUT`, `_INPUT_UNION`, `INPUT`**
  - *5-year-old version:* Little digital envelopes shaped *just* the way Windows expects when someone pretends to press a key (`40` bytes wide on 64-bit Windows, `28` bytes wide on 32-bit Windows).
- **`class ClickOutcome(Enum)`**
  - Two possible answers from waiting for a click: `EXTERNAL_CLICK` (you clicked another app!) or `CANCELLED` (you pressed `Esc` or clicked Cancel).
- **Key & Window Constants**
  - Virtual keys (`VK_LBUTTON`, `VK_TAB`, `VK_RETURN`, `VK_SHIFT`, `VK_CONTROL`, `VK_MENU` for Alt, `VK_ESCAPE`, `VK_LWIN`, `VK_RWIN`), input flags (`KEYEVENTF_KEYUP`, `KEYEVENTF_UNICODE`, etc.), `GA_ROOT`, and hotkey constants (`MOD_ALT`, `MOD_CONTROL`, `MOD_NOREPEAT`, `WM_HOTKEY`, `WM_QUIT`).

#### Helper, Click-Detection, Scheduling & Typing Functions

| Function / Class | 5-Year-Old Explanation | Exact Technical Behavior |
| :--- | :--- | :--- |
| `is_key_pressed(vk)` | Checks if a specific key or mouse button is being held down right this second. | Calls `user32.GetAsyncKeyState(vk) & 0x8000` and returns `bool`. |
| `get_cursor_pos()` | Asks Windows: *"Where on the screen is the mouse arrow pointing right now?"* | Calls `user32.GetCursorPos` into a `wintypes.POINT`, raising `ctypes.WinError` on failure. |
| `is_point_inside_window(hwnd, pt)` | Checks if a mouse click landed inside Mini Keyboard Typer's own box or somewhere outside it. | Calls `WindowFromPoint(pt)` and checks `GetAncestor(target_hwnd, GA_ROOT) == hwnd` (or `target_hwnd == hwnd`). Falls back to `GetWindowRect(hwnd)` only when `WindowFromPoint` returned no window handle. |
| `_make_vk_input(vk, key_up=False)` | Wraps a special key (like `Enter`, `Shift`, or `Tab`) into a Windows keyboard envelope. | Builds an `INPUT(type=INPUT_KEYBOARD)` using `wVk=vk` and `dwFlags=KEYEVENTF_KEYUP` (if `key_up`) or `0`. |
| `_make_unicode_input(code_unit, key_up=False)` | Wraps any character piece (letters, accents, emojis) into a Windows Unicode envelope. | Builds an `INPUT(type=INPUT_KEYBOARD)` with `wVk=0`, `wScan=code_unit`, and `KEYEVENTF_UNICODE` (plus `KEYEVENTF_KEYUP` if `key_up`). |
| `send_inputs(inputs)` | Drops a stack of keystroke envelopes into Windows' mailbox so Windows types them! | Converts `inputs` into a `(INPUT * len(items))` C array and calls `user32.SendInput`. Raises `OSError` if fewer events were injected than requested. |
| `normalize_text(text)` | Makes all line breaks look the same so Enter doesn't accidentally get pressed twice. | Replaces `"\r\n"` and `"\r"` with `"\n"`. |
| `build_char_inputs(ch, shift_enter=False)` | Turns one character into "press down + let go" steps! Even knows how to split fancy emojis (like 🚀) into two UTF-16 halves, and how to hold `Shift` + `Enter`. | Handles `"\n"` (`VK_RETURN`, or `VK_SHIFT` down -> `VK_RETURN` down/up -> `VK_SHIFT` up if `shift_enter=True`), `"\t"` (`VK_TAB` down/up), and all other characters by encoding as `"utf-16-le"` and emitting down/up `KEYEVENTF_UNICODE` pairs per 2-byte code unit (supporting both BMP characters and surrogate pairs). |
| `wait_modifiers_released(timeout=1.0)` | Waits up to 1 second if your fingers are still holding `Ctrl`, `Alt`, `Shift`, or `Win` — so typing `a` doesn't accidentally trigger `Ctrl+A`! | Polls `VK_CONTROL`, `VK_MENU`, `VK_SHIFT`, `VK_LWIN`, `VK_RWIN` every `0.015s` until none are pressed or `timeout` expires. |
| `wait_for_external_click(app_hwnd, stop_event, focus_settle_sec=0.15, poll_sec=0.015)` | Watches patiently until you left-click and let go *outside* our window. Ignores clicks on our own buttons, and cancels immediately if you hit `Esc`! | First waits for any leftover `VK_LBUTTON` press (from clicking the Type button) to release. Loops polling `stop_event` and `VK_ESCAPE`; on `VK_LBUTTON` down, reads `get_cursor_pos()`, waits for button release, skips if `is_point_inside_window(app_hwnd, pt)` is True, sleeps `focus_settle_sec` (`0.15s`), calls `wait_modifiers_released(timeout=0.75)`, and returns `ClickOutcome.EXTERNAL_CLICK`. |
| `build_delay_schedule(text, wpm=20.0, human_cadence=True, rng=None)` | Plans out *when* to press each key so it sounds like human fingers (or a steady robot if you turn human rhythm off). | Computes `target_avg = 60.0 / (max(1.0, wpm) * 5.0)` (5 chars/word). Steady mode returns uniform `[target_avg] * (n - 1) + [0.0]`. Human mode uses `target_avg * 0.58 * triangular(0.45, 1.45, 0.9)`, speeds repeated alpha chars (`* 0.65`), slows uppercase/punctuation (`* 1.22`), adds extra pauses for spaces, `,;:`, and `.!?\n` (with occasional longer breaks), floors at `0.02s`, and for `n >= 10` scales the schedule within `[0.65, 1.45]` to stay centered near target WPM. |
| `type_text(text, stop_event, char_delay_sec=None, wpm=20.0, human_cadence=True, rng=None, shift_enter=False, on_progress=None)` | The typing engine itself! Sends each character one by one, checks for `Esc` between *and* during pauses, and reports `(typed, completed)`. | Normalizes `text`, picks fixed or `build_delay_schedule` delays, iterates each char: checks `stop_event` / `VK_ESCAPE`, calls `build_char_inputs` + `send_inputs`, invokes `on_progress(typed, total)`, and sleeps in `<= 0.02s` slices checking `stop_event` / `VK_ESCAPE` so stopping is instant. Returns `(chars_typed, completed)`. |

#### `class GlobalHotkeyListener`

Runs a tiny dedicated Win32 message thread listening for **`Ctrl + Alt + K`**.

| Method / Property | 5-Year-Old Explanation | Exact Technical Behavior |
| :--- | :--- | :--- |
| `__init__(on_trigger)` | Remembers what function to call when `Ctrl+Alt+K` is pressed. | Stores callback and initializes thread/event tracking (`HOTKEY_ID = 1`). |
| `is_running` (property) | Answers *"Is the hotkey ear currently awake?"* | Returns `True` if `_thread` exists and `is_alive()`. |
| `start()` | Wakes up the background ear and asks Windows to reserve `Ctrl+Alt+K` for us. | Spawns daemon `_run` thread, waits up to `2.0s` on `_ready`, and returns whether `RegisterHotKey` succeeded. |
| `stop()` | Tells the background ear goodnight and cleans up the shortcut. | Posts `WM_QUIT` to `_thread_id` via `user32.PostThreadMessageW`, joins thread up to `1.5s`, and resets state. |
| `_run()` | Listens in a loop for Windows to tap it on the shoulder when `Ctrl+Alt+K` is pressed. | Records `GetCurrentThreadId()`, forces a Win32 message queue via `PeekMessageW`, registers `Ctrl+Alt+K` (`MOD_CONTROL \| MOD_ALT \| MOD_NOREPEAT`, `ord("K")`), runs `GetMessageW` loop calling `_on_trigger()` on `WM_HOTKEY`, and always calls `UnregisterHotKey` in `finally`. |

---

### 3. `run.bat` & `create_shortcut.bat` — The Silent Shortcut Launchers

- **`run.bat`** (*5-year-old version:* A double-click doorbell that opens the app quietly without leaving an ugly black command window behind!)
  - *How it works:* Changes directory to `%~dp0` (the project folder), checks if `pythonw` is available (`where pythonw >nul 2>nul`), and runs `start "" pythonw app.py` (or falls back to `python app.py` if `pythonw` isn't found).
- **`create_shortcut.bat`** (*5-year-old version:* Gives the doorbell a cute picture badge!)
  - *How it works:* Because Windows `.bat` files are plain text and cannot hold an embedded icon themselves, this helper uses built-in PowerShell (`WScript.Shell`) to generate `Mini Keyboard Typer.lnk` pointing to `run.bat` with `assets\app-icon.ico` (`WindowStyle = 7` minimized).

---

### 4. `test_typer.py` — The Safety Checkers

Contains **10 unit tests** split across 3 test classes (using `unittest.mock.patch` so tests run safely without typing real keys on your screen!):

- **`TestWinInputStructures`** (4 tests):
  1. `test_input_struct_size_matches_win32_abi` — verifies `ctypes.sizeof(INPUT)` is `40` bytes on 64-bit Python (or `28` on 32-bit).
  2. `test_normalize_text` — verifies `\r\n` and `\r` convert cleanly to `\n`.
  3. `test_build_char_inputs_unicode_and_surrogate_pair` — verifies ASCII `'A'` produces 2 Unicode events and emoji `'🚀'` (`U+1F680`) produces 4 UTF-16 surrogate-pair events (`0xD83D`, `0xDE80`).
  4. `test_build_char_inputs_newline_and_tab` — verifies `\t`, `\n`, and `shift_enter=True` (`Shift` down -> `Return` down/up -> `Shift` up).
- **`TestTypingAndClickLogic`** (5 tests):
  5. `test_type_text_completes_and_reports_progress` — verifies all 4 normalized chars send and progress callbacks fire `(1, 4)` through `(4, 4)`.
  6. `test_type_text_stops_on_stop_event` — verifies typing stops immediately when `stop_event` is triggered.
  7. `test_wait_for_external_click_ignores_internal_then_accepts_external` — simulates clicking inside the app (ignored) followed by clicking outside (accepted).
  8. `test_wait_for_external_click_cancels_on_escape` — verifies pressing `Esc` returns `ClickOutcome.CANCELLED`.
  9. `test_build_delay_schedule_20wpm_human_and_steady` — verifies human mode has varied intervals, longer pauses on `.` than `l`, stays near `20 WPM` (`15–26 WPM`), and steady mode produces exact `0.60s` gaps.
- **`TestMiniTyperApp`** (1 test):
  10. `test_app_instantiation_defaults_and_text_edit` — verifies GUI defaults (`always_on_top=False`, `wpm=20`, `human_cadence=True`), character/line/ETA counter, `clear_text()`, and that cancelled runs keep text while completed runs clear it.

---

## 🧪 Running the Tests

Run all 10 unit tests from the project folder:

```powershell
python -m unittest discover -v
```

Expected output:
```text
Ran 10 tests in ~1.0s

OK
```

---

## 💡 Troubleshooting & Tips

- **Nothing types into an Admin / Elevated window (like Task Manager or an Admin PowerShell):**
  Windows blocks normal programs from sending keystrokes into Administrator windows (a built-in Windows security rule called UIPI). Run the target app normally, or run `app.py` with matching privileges only if needed.
- **`Ctrl+Alt+K` says "already in use by another app":**
  Another program on your PC already claimed `Ctrl+Alt+K`. You can still use the app normally and click **Minimize** or the taskbar icon whenever you want!
- **Typing into chat apps submits the message on every new line:**
  Tick **`Shift+Enter for newlines`** before clicking **Type (Click Outside Window)**.
- **Need to stop *right now*?**
  Press **`Esc`** on your keyboard or click **`Cancel / Stop (Esc)`**.

---

## 📄 License

This project is open source under the [MIT License](LICENSE). You are free to use, share, and modify it!
