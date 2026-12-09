# HP Control Center (v2.2.0)

[English](#hp-control-center-v220) | [Magyar](#hp-control-center-v220---magyar)

PyQt6 control panel for HP EliteBook laptops (tested on HP EliteBook 850 G8) running Fedora Linux with KDE Plasma 6 (Wayland).

## Features

* **Overview:** System status, CPU usage, and battery telemetry.
* **Battery & Power:** Charge thresholds and power profile switching.
* **Hardware & Sensors:** Temperatures, sensor readings, and ambient light sensor (ALS) auto-brightness and contrast (`als-brightness.py`, `als-contrast.py`, `generate-icc.py`).
* **Biometrics (Howdy IR & fprintd):**
  * Hardware detection for IR camera (`/dev/video*`), fingerprint reader, and TPM 2.0.
  * Live mirrored IR camera preview during face enrollment.
  * Add/delete/list face models, adjust `certainty` threshold, and generate SELinux policy rules.
  * PAM toggles for Login (SDDM / Plasma), Lock Screen (KDE), and `sudo`. Once saved, authentication works directly via Linux PAM without the app running in the background.
* **Updates:** System and package update checks.

## Installation (Fedora)

```bash
sudo dnf install -y python3-pyqt6 python3-opencv
git clone [https://github.com/zstari/hp-control-center.git](https://github.com/zstari/hp-control-center.git)
cd hp-control-center
chmod +x install.sh
./install.sh
```

To use IR facial recognition, install `howdy` via the Biometrics tab.

## PAM Safety & Recovery

The Biometrics tab edits `/etc/pam.d/` files. Safeguards in place:

* **`sufficient` flag:** Howdy is added as `sufficient`. If the camera is covered, it's too dark, or Howdy breaks after an update, PAM falls back to your password.
* **TTY login (`Ctrl + Alt + F3`):** `/etc/pam.d/login` is untouched, so console login with a password always remains available.
* **Manual cleanup:** Remove all Howdy PAM lines with:

```bash
sudo sed -i '/pam_howdy.so/d' /etc/pam.d/kde /etc/pam.d/sddm /etc/pam.d/plasmalogin /etc/pam.d/sudo 2>/dev/null
```

## Disclaimer

This tool modifies system configuration files (PAM, systemd, hardware sysfs attributes). Use it at your own risk. No warranty is provided, and the author is not responsible for system issues or data loss.

---

# HP Control Center (v2.2.0) - Magyar

PyQt6 vezérlőpult HP EliteBook laptopokhoz (HP EliteBook 850 G8-on tesztelve) Fedora Linux és KDE Plasma 6 (Wayland) alá.

## Funkciók

* **Áttekintés:** Rendszerállapot, CPU- és akkumulátor-adatok.
* **Akku és Teljesítmény:** Töltési limitek és teljesítményprofilok kezelése.
* **Hardver és Szenzorok:** Hőmérsékletek, szenzorok, valamint környezeti fényérzékelőre (ALS) épülő automatikus fényerő- és kontrasztszabályozás (`als-brightness.py`, `als-contrast.py`, `generate-icc.py`).
* **Biometria (Howdy IR & fprintd):**
  * Hardverdetektálás: IR kamera (`/dev/video*`), ujjlenyomat-olvasó, TPM 2.0.
  * Élő, tükrözött IR kamera-előnézet új arc hozzáadásakor.
  * Arcmodellek kezelése (hozzáadás, törlés, lista), `certainty` küszöb állítása és SELinux-szabály generálása.
  * PAM-kapcsolók a Bejelentkezéshez (SDDM / Plasma), a Záróképernyőhöz (KDE) és a `sudo`-hoz. Mentés után a Linux PAM közvetlenül kezeli a hitelesítést, a programnak nem kell a háttérben futnia.
* **Frissítések:** Rendszer- és csomagfrissítések ellenőrzése.

## Telepítés (Fedora)

```bash
sudo dnf install -y python3-pyqt6 python3-opencv
git clone [https://github.com/zstari/hp-control-center.git](https://github.com/zstari/hp-control-center.git)
cd hp-control-center
chmod +x install.sh
./install.sh
```

Az arcfelismeréshez a `howdy` csomag a Biometria fülről telepíthető.

## PAM biztonság és visszaállítás

A Biometria fül `/etc/pam.d/` fájlokat módosít, az alábbi védelmekkel:

* **`sufficient` mód:** A Howdy `sufficient` jelzővel kerül a PAM-láncba. Ha a kamera le van takarva, túl sötét van, vagy egy frissítés után nem működik, a rendszer azonnal kéri a jelszót.
* **TTY konzol (`Ctrl + Alt + F3`):** A `/etc/pam.d/login` fájlhoz nem nyúl a program, így a szöveges konzolon mindig be tudsz lépni jelszóval.
* **Vészhelyzeti törlés:** Az összes Howdy PAM-sor eltávolítása egy paranccsal:

```bash
sudo sed -i '/pam_howdy.so/d' /etc/pam.d/kde /etc/pam.d/sddm /etc/pam.d/plasmalogin /etc/pam.d/sudo 2>/dev/null
```

## Felelősségkizárás

A program rendszerszintű fájlokat módosít (PAM, systemd, hardveres jogosultságok). Mindenki kizárólag a saját felelősségére használja, garancia nélkül. A fejlesztő nem vállal felelősséget az esetleges rendszerhibákért vagy adatvesztésért.
