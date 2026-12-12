"""Unit tests for win_input and MiniTyperApp."""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import random
import struct
import threading
import tkinter as tk
import unittest
from unittest.mock import patch

import app
import win_input


class TestWinInputStructures(unittest.TestCase):
    def test_input_struct_size_matches_win32_abi(self) -> None:
        pointer_bits = struct.calcsize("P") * 8
        expected = 40 if pointer_bits == 64 else 28
        self.assertEqual(ctypes.sizeof(win_input.INPUT), expected)

    def test_normalize_text(self) -> None:
        self.assertEqual(win_input.normalize_text("a\r\nb\rc\nd"), "a\nb\nc\nd")

    def test_build_char_inputs_unicode_and_surrogate_pair(self) -> None:
        ascii_events = win_input.build_char_inputs("A")
        self.assertEqual(len(ascii_events), 2)
        self.assertEqual(ascii_events[0].ki.wScan, ord("A"))
        self.assertEqual(ascii_events[0].ki.dwFlags, win_input.KEYEVENTF_UNICODE)
        self.assertEqual(
            ascii_events[1].ki.dwFlags,
            win_input.KEYEVENTF_UNICODE | win_input.KEYEVENTF_KEYUP,
        )

        # Surrogate pair character (U+1F680 ROCKET) -> 2 UTF-16 code units -> 4 events
        emoji_events = win_input.build_char_inputs("🚀")
        self.assertEqual(len(emoji_events), 4)
        self.assertEqual(emoji_events[0].ki.wScan, 0xD83D)
        self.assertEqual(emoji_events[2].ki.wScan, 0xDE80)

    def test_build_char_inputs_newline_and_tab(self) -> None:
        tab_events = win_input.build_char_inputs("\t")
        self.assertEqual([e.ki.wVk for e in tab_events], [win_input.VK_TAB, win_input.VK_TAB])

        enter_events = win_input.build_char_inputs("\n", shift_enter=False)
        self.assertEqual(
            [e.ki.wVk for e in enter_events],
            [win_input.VK_RETURN, win_input.VK_RETURN],
        )

        shift_enter_events = win_input.build_char_inputs("\n", shift_enter=True)
        self.assertEqual(
            [e.ki.wVk for e in shift_enter_events],
            [
                win_input.VK_SHIFT,
                win_input.VK_RETURN,
                win_input.VK_RETURN,
                win_input.VK_SHIFT,
            ],
        )
        self.assertEqual(shift_enter_events[0].ki.dwFlags, 0)
        self.assertEqual(shift_enter_events[-1].ki.dwFlags, win_input.KEYEVENTF_KEYUP)


class TestTypingAndClickLogic(unittest.TestCase):
    def test_type_text_completes_and_reports_progress(self) -> None:
        sent_batches = []
        progress_calls = []
        stop_event = threading.Event()

        with patch.object(win_input, "is_key_pressed", return_value=False), patch.object(
            win_input, "send_inputs", side_effect=lambda evs: sent_batches.append(evs) or len(evs)
        ):
            typed, completed = win_input.type_text(
                "hi\r\n!",
                stop_event=stop_event,
                char_delay_sec=0.0,
                on_progress=lambda t, n: progress_calls.append((t, n)),
            )

        self.assertTrue(completed)
        self.assertEqual(typed, 4)
        self.assertEqual(len(sent_batches), 4)
        self.assertEqual(progress_calls, [(1, 4), (2, 4), (3, 4), (4, 4)])

    def test_type_text_stops_on_stop_event(self) -> None:
        stop_event = threading.Event()

        def fake_send(evs):
            stop_event.set()
            return len(evs)

        with patch.object(win_input, "is_key_pressed", return_value=False), patch.object(
            win_input, "send_inputs", side_effect=fake_send
        ):
            typed, completed = win_input.type_text(
                "abcdef",
                stop_event=stop_event,
                char_delay_sec=0.0,
            )

        self.assertFalse(completed)
        self.assertEqual(typed, 1)

    def test_wait_for_external_click_ignores_internal_then_accepts_external(self) -> None:
        stop_event = threading.Event()
        # Sequence of VK_LBUTTON states:
        # 1) initially released (False)
        # 2) internal click: down (True), up (False)
        # 3) external click: down (True), up (False)
        lbutton_states = iter([False, True, False, True, False])
        inside_results = iter([True, False])

        def fake_is_key_pressed(vk: int) -> bool:
            if vk == win_input.VK_ESCAPE:
                return False
            if vk == win_input.VK_LBUTTON:
                return next(lbutton_states, False)
            return False

        with patch.object(win_input, "is_key_pressed", side_effect=fake_is_key_pressed), patch.object(
            win_input, "get_cursor_pos", return_value=wintypes.POINT(100, 100)
        ), patch.object(
            win_input, "is_point_inside_window", side_effect=lambda _h, _p: next(inside_results)
        ), patch.object(
            win_input, "wait_modifiers_released"
        ):
            outcome = win_input.wait_for_external_click(
                app_hwnd=12345,
                stop_event=stop_event,
                focus_settle_sec=0.0,
                poll_sec=0.0,
            )

        self.assertEqual(outcome, win_input.ClickOutcome.EXTERNAL_CLICK)

    def test_wait_for_external_click_cancels_on_escape(self) -> None:
        stop_event = threading.Event()

        def fake_is_key_pressed(vk: int) -> bool:
            return vk == win_input.VK_ESCAPE

        with patch.object(win_input, "is_key_pressed", side_effect=fake_is_key_pressed):
            outcome = win_input.wait_for_external_click(
                app_hwnd=12345,
                stop_event=stop_event,
                focus_settle_sec=0.0,
                poll_sec=0.0,
            )

        self.assertEqual(outcome, win_input.ClickOutcome.CANCELLED)

    def test_build_delay_schedule_20wpm_human_and_steady(self) -> None:
        sample = "Hello world, this is a natural test sentence. And another line!\nDone."
        rng = random.Random(42)
        human_delays = win_input.build_delay_schedule(
            sample, wpm=20, human_cadence=True, rng=rng
        )
        self.assertEqual(len(human_delays), len(sample))
        self.assertEqual(human_delays[-1], 0.0)
        # Should have genuine randomness across character delays
        self.assertGreater(len(set(round(d, 4) for d in human_delays[:-1])), 10)

        # Average delay at 20 WPM should stay close to 0.60s/char (within 15-26 WPM)
        avg_delay = sum(human_delays[:-1]) / (len(sample) - 1)
        effective_wpm = 60.0 / (avg_delay * 5.0)
        self.assertGreaterEqual(effective_wpm, 15.0)
        self.assertLessEqual(effective_wpm, 26.0)

        # Sentence boundary ('.') should generally pause longer than a plain letter ('l')
        letter_idx = sample.index("l")
        period_idx = sample.index(".")
        self.assertGreater(human_delays[period_idx], human_delays[letter_idx])

        # Steady mode produces exact uniform 0.60s per char at 20 WPM
        steady_delays = win_input.build_delay_schedule(
            sample, wpm=20, human_cadence=False
        )
        self.assertAlmostEqual(steady_delays[0], 0.6, places=5)
        self.assertEqual(steady_delays[-1], 0.0)


class TestMiniTyperApp(unittest.TestCase):
    def test_app_instantiation_defaults_and_text_edit(self) -> None:
        root = tk.Tk()
        root.withdraw()
        try:
            with patch.object(win_input.GlobalHotkeyListener, "start", return_value=True), patch.object(
                win_input.GlobalHotkeyListener, "stop"
            ):
                gui = app.MiniTyperApp(root)
                self.assertFalse(gui.always_on_top_var.get())
                self.assertEqual(gui.wpm_var.get(), 20)
                self.assertTrue(gui.human_cadence_var.get())
                gui.text_box.insert("1.0", "hello\nworld")
                gui._update_counts()
                self.assertEqual(
                    gui.count_var.get(), "11 chars | 2 lines | ~6s @ 20 WPM"
                )
                gui.clear_text()
                self.assertEqual(gui.count_var.get(), "0 chars | 0 lines")

                # Preserves text when cancelled, clears text when completed
                gui.text_box.insert("1.0", "keep on cancel")
                gui._set_busy(True)
                gui._finish_worker("Stopped", clear_editor=False)
                self.assertEqual(gui.text_box.get("1.0", "end-1c"), "keep on cancel")

                gui._set_busy(True)
                gui._finish_worker("Done", clear_editor=True)
                self.assertEqual(gui.text_box.get("1.0", "end-1c"), "")
                self.assertEqual(gui.count_var.get(), "0 chars | 0 lines")

                gui.on_close()
        except Exception:
            if root.winfo_exists():
                root.destroy()
            raise


if __name__ == "__main__":
    unittest.main(verbosity=2)
