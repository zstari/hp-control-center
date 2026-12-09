#!/usr/bin/env bash
set -e
mkdir -p ~/.local/bin ~/.config/systemd/user ~/.local/share/applications
cp hp-control.py als-contrast.py als-brightness.py biometrics.py ~/.local/bin/
chmod +x ~/.local/bin/hp-control.py ~/.local/bin/als-contrast.py ~/.local/bin/als-brightness.py
python3 generate-icc.py
cp systemd/als-contrast.service systemd/als-brightness.service ~/.config/systemd/user/
systemctl --user daemon-reload
printf "[Desktop Entry]\nName=HP Control Center\nExec=%s/.local/bin/hp-control.py\nIcon=preferences-system-power\nTerminal=false\nType=Application\nCategories=System;Settings;\n" "$HOME" > ~/.local/share/applications/hp-control-center.desktop
echo "Telepites kesz!"
