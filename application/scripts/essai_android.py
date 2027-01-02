#!/usr/bin/env python3
"""Opens the app on a connected (virtual) phone and goes through the main screens, without a connection at the end.

    python3 scripts/essai_android.py app.apk      # screenshots and log in essai/
"""
import html
import re
import subprocess
import sys
import time
from pathlib import Path

APP, OUT = "com.actubasics.app", Path("essai")
OUT.mkdir(exist_ok=True)
shots = 0
missing = []


def adb(*a, binary=False):
    r = subprocess.run(["adb", *a], capture_output=True, timeout=120)
    return r.stdout if binary else r.stdout.decode(errors="replace")


def screen():
    adb("shell", "uiautomator", "dump", "/sdcard/ui.xml")
    return html.unescape(adb("shell", "cat", "/sdcard/ui.xml")).replace("\u00a0", " ")


def find(text, wait=15):
    end = time.time() + wait
    while time.time() < end:
        page = screen()
        if "access your contacts" in page and "contacts never" not in text:      # the virtual phone's own keyboard asks this, not the app
            tap("(?i)^don.t allow$|contacts never")
            continue
        for node in re.findall(r"<node [^>]*>", page):
            label = " ".join(re.findall(r'(?:text|content-desc)="([^"]*)"', node)).strip()
            box = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', node)
            if re.search(text, label) and box:
                x1, y1, x2, y2 = map(int, box.groups())
                if x2 > x1 and y2 > y1:
                    return (x1 + x2) // 2, (y1 + y2) // 2
        time.sleep(1)
    shot("missing")
    missing.append(text)         # go on with the other screens; the run fails at the end
    print("Not found on the screen:", text)


def tap(text):
    at = find(text)
    if not at:
        return
    x, y = at
    adb("shell", "input", "tap", str(x), str(y))
    time.sleep(1.5)


def seen(text, wait=8):
    end = time.time() + wait
    while time.time() < end:
        if any(re.search(text, x) for x in re.findall(r'(?:text|content-desc)="([^"]*)"', screen())):
            return True
    return False


def shot(name):
    global shots
    shots += 1
    (OUT / f"{shots:02d}-{name}.png").write_bytes(adb("exec-out", "screencap", "-p", binary=True))


def save_log():
    log = adb("logcat", "-d")
    lines = [x for x in log.splitlines() if re.search(r"ReactNative|AndroidRuntime|FATAL|actubasics|ExoPlayer|DEBUG|SoLoader|libc ", x)]
    (OUT / "log.txt").write_text("\n".join(lines))
    print("\n".join([x for x in lines if re.search(r" [EF] ", x)][:60]))
    return log


def main():
    print(adb("install", "-r", sys.argv[1]))
    adb("shell", "pm", "grant", "com.android.inputmethod.latin", "android.permission.READ_CONTACTS")   # otherwise its keyboard asks in the middle of a word
    adb("logcat", "-c")
    start = adb("shell", "am", "start", "-W", "-n", f"{APP}/.MainActivity")
    print(start)
    for _ in range(3):           # just after the phone has started, its home screen can come back in front
        time.sleep(4)
        if APP in adb("shell", "dumpsys", "activity", "activities").split("ResumedActivity", 1)[-1][:200]:
            break
        adb("shell", "am", "start", "-W", "-n", f"{APP}/.MainActivity")
    back = lambda: (adb("shell", "input", "keyevent", "4"), time.sleep(2))
    down = lambda: (adb("shell", "input", "swipe", "540", "1700", "540", "700", "400"), time.sleep(1))
    find("^(Continuer|Continue)", 60); shot("welcome")
    tap("^Français$"); tap("^Continuer$"); tap("^Parcours actuariel"); shot("path"); tap("^Continuer$"); tap("19:00"); shot("pace"); tap("^Commencer$")
    if seen("(?i)^(allow|autoriser)$"):
        tap("(?i)^(allow|autoriser)$")
    # The account is required. In this build only, the code 000000 opens a local account (no mailbox here).
    find("Crée ton compte"); shot("signin"); tap("^Ton adresse e-mail"); adb("shell", "input", "text", "essai@example.org"); time.sleep(2); shot("keyboard")
    tap("^Recevoir un code$")                                  # the keyboard is still open, as for a real person
    if not seen("Tape ton code", 6):
        print("The button needed a second touch: email"); tap("^Recevoir un code$")
    find("Tape ton code"); time.sleep(1); adb("shell", "input", "text", "000000"); time.sleep(2); shot("code"); tap("^Me connecter$")
    if seen("Tape ton code", 3):
        print("The button needed a second touch: code"); tap("^Me connecter$")
    find("Ton objectif du jour"); shot("today")
    print("reminder:", "actubasics" in adb("shell", "dumpsys", "alarm"))
    # A session: a question, the formulas, a calculation by hand.
    tap("^Parcours$|^Parcours,"); shot("paths"); tap("^Parcours actuariel"); down(); shot("path-sessions"); back()
    adb("shell", "am", "start", "-W", "-a", "android.intent.action.VIEW", "-d", "actubasics:///session/a1-s02", "-p", APP); time.sleep(3)
    find("Taux nominaux"); shot("session")
    tap("^Se situer"); tap("supérieur à 6"); shot("question"); tap("^Vérifier$"); find("Pourquoi"); shot("why")
    tap("^Continuer$"); back(); shot("back-asks"); tap("^Quitter$")
    tap("^Comprendre"); time.sleep(1); shot("formulas"); back()
    down(); tap("^Calculer à la main"); time.sleep(1); shot("by-hand"); back()
    down(); down(); tap("^Le cours complet"); time.sleep(1); shot("course"); down(); down(); shot("course-formulas"); back()
    # The video in YouTube's own player, and the PDF of a summary sheet.
    adb("shell", "am", "start", "-W", "-a", "android.intent.action.VIEW", "-d", "actubasics:///video/blZ5TAIsz1s", "-p", APP); time.sleep(14); shot("video")
    adb("shell", "am", "start", "-W", "-a", "android.intent.action.VIEW", "-d", "actubasics:///sheet/2026-12-manga-act-a1s02-taux-nominaux-paiements-mensuels", "-p", APP); find("Fiche résumé"); shot("sheet")
    for _ in range(14):
        if seen("Enregistrer ou partager", 1):
            break
        adb("shell", "input", "swipe", "540", "1900", "540", "400", "250")
    time.sleep(1); tap("Enregistrer ou partager"); time.sleep(9); shot("pdf")
    if seen("demande une connexion", 2):
        missing.append("the PDF could not be downloaded")
    back()
    # Without a connection.
    adb("shell", "svc", "wifi", "disable"); adb("shell", "svc", "data", "disable"); time.sleep(3)
    adb("shell", "am", "force-stop", APP); adb("shell", "am", "start", "-W", "-n", f"{APP}/.MainActivity")
    find("Ton objectif du jour", 40); shot("offline-today")
    tap("^Vidéos$|^Vidéos,"); time.sleep(2); shot("videos"); tap("^Réviser$|^Réviser,"); shot("review"); tap("^Moi$|^Moi,"); shot("me")
    adb("shell", "am", "start", "-W", "-a", "android.intent.action.VIEW", "-d", "actubasics:///session/play?id=a1-s02\\&part=rappel", "-p", APP); time.sleep(3); shot("offline-formulas")
    adb("shell", "cmd", "uimode", "night", "yes"); time.sleep(3); shot("dark")
    log = save_log()
    if f"Process: {APP}" in log or "FATAL EXCEPTION" in log:
        raise SystemExit("The app stopped: see log.txt")
    if missing:
        raise SystemExit(f"Not found: {missing}")
    print("OK: every screen opened")


if __name__ == "__main__":
    main()
