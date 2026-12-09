# HP Control Center (v2.2.0)

PyQt6 vezérlőközpont HP EliteBook laptopokhoz (tesztelve: HP EliteBook 850 G8) Fedora Linux / KDE Plasma 6 (Wayland) rendszeren.

## Főbb funkciók

* **Áttekintés:** Rendszerállapot, CPU- és akkumulátor-adatok.
* **Akku és Teljesítmény:** Töltési limitek és teljesítményprofilok.
* **Hardver és Szenzorok:** Hőmérsékletek, szenzorok, automatikus fényerő- és kontrasztszabályozás (`als-brightness.py`, `als-contrast.py`, `generate-icc.py`).
* **Biometria (Howdy IR & fprintd):**
  * Automatikus hardverdetektálás (IR kamera, ujjlenyomat-olvasó, TPM 2.0).
  * Élő, tükrözött IR kamera-előnézet új arcprofil rögzítésekor.
  * Arcprofilok kezelése, `certainty` küszöb állítása, egygombos SELinux-javítás.
  * PAM-választó: Bejelentkezés (SDDM / Plasma), Záróképernyő (KDE) és `sudo`.
* **Frissítések:** Rendszerfrissítések gyors ellenőrzése.

## Telepítés (Fedora)

    sudo dnf install -y python3-pyqt6 python3-opencv
    git clone https://github.com/zstari/hp-control-center.git
    cd hp-control-center
    chmod +x install.sh
    ./install.sh
