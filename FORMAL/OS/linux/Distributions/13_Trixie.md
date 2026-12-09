
## Підтримка архітектур
  * Додає **офіційну підтримку riscv64** ([LinuxConfig][5], [Wikipedia][1]).
  * **Припиняє підтримку** mipsel, armel, та i386 інсталяторів. i386-версії залишаються частково доступними лише через multiarch на amd64-системах з SSE2 ([Wikipedia][1], [Yahoo Tech][2], [LWN.net][3], [gadget-rumours.com][6]).

---

## 3. Пакети та оновлення ПЗ
  * Близько **59 551 пакета** (з них 11 000+ нових, понад 42 800 оновлених, близько 9 500 видалено) ([LinuxConfig][5], [Digital Tech & Productivity Tips][7]).
  * Або згідно LWN, **69 830 пакетів**: 14 100 нових, 44 326 оновлених, 8 840 видалених; сумарний розмір \~403 ГБ ([LWN.net][3]).
  * Ключове ПЗ: LibreOffice 25, GCC 14.2, Python 3.13, Emacs 30.1, MariaDB 11.8, OpenJDK 21, PostgreSQL 17, GIMP 3.0.4 ([LinuxConfig][5], [LinuxEnCaja][8]).

---

## 4. Настільні середовища
  * **GNOME 48** — кардинально оновлений, поруч із поліпшеннями UI, у тому числі цифрове благополуччя, покращення повідомлень, battery health tool ([Yahoo Tech][2], [LinuxEnCaja][8]).
  * **KDE Plasma 6.x** (версії 6.3–6.3.6), побудований на Qt 6 та KDE Frameworks 6 ([Debian][9], [IT'S FOSS][10], [gadget-rumours.com][6]).
  * Також підтримуються Xfce 4.20, LXQt 2.1.0 — оновлені версії інших DE ([LinuxConfig][5], [gadget-rumours.com][6]).

---

## 5. Безпека та системні покращення
  * Hardening: **Intel CET**, **PAC** і **BTI** для amd64/arm64 — захист від ROP/JOP атак ([LinuxConfig][5], [LinuxEnCaja][8]).
  * **HTTP Boot** у Debian Installer для UEFI/U-Boot систем ([LinuxConfig][5]).
  * **64-bit time\_t**, вирішує проблему Y2038 (усі архітектури, окрім i386) ([Digital Tech & Productivity Tips][7], [LinuxConfig][5]).
  * За замовчуванням `/tmp` монтується як **tmpfs** — швидше, менше знос SSD, підвищена безпека ([Digital Tech & Productivity Tips][7], [LinuxEnCaja][8]).
  * APT 3.0: color output, Sequoia підпис (новий бекенд), формат deb822 .sources, відмова apt-key ([LinuxEnCaja][8], [Yahoo Tech][2], [gadget-rumours.com][6]).
  * Нова область репозиторію **non-free-firmware** — краще відокремлення прошивок для користувача ([System Administration][11]).

---

## 6. Підтримка та стабільність
* **Debian 13**, реліз 2025, ймовірно отримає підтримку до 2030 року ([LWN.net][3]).
* DE-середовища: користувачі підкреслюють велике покращення Plasma 6 над Plasma 5.27, зокрема під Wayland, більш плавна робота, як і очікувалось ([Reddit][13]).

---

[1]: https://en.wikipedia.org/wiki/Debian_version_history?utm_source=chatgpt.com "Debian version history"
[2]: https://tech.yahoo.com/computing/articles/debian-13-trixie-8-biggest-180017922.html?utm_source=chatgpt.com "Debian 13 \"Trixie\" Is Here: The 8 Biggest Changes"
[3]: https://lwn.net/Articles/1033134?utm_source=chatgpt.com "Debian 13 (\"trixie\") released [LWN.net]"
[4]: https://fr.wikipedia.org/wiki/Historique_des_versions_de_Debian?utm_source=chatgpt.com "Historique des versions de Debian"
[5]: https://linuxconfig.org/whats-new-in-debian-13-trixie-risc-v-support-and-enhanced-security?utm_source=chatgpt.com "What's New in Debian 13 Trixie: RISC-V Support and Enhanced Security - LinuxConfig"
[6]: https://www.gadget-rumours.com/debian-13-trixie-released-new-features-architecture-support-whats-new/?utm_source=chatgpt.com "Debian 13 \"Trixie\" Released: New Features, Architecture Support & What’s New | Gadget Rumours"
[7]: https://dtptips.com/debian-13-trixie-review-11-game-changing-features-that-make-it-the-biggest-release-in-years/?utm_source=chatgpt.com "Debian 13 Trixie Review: 11 Game-Changing Features That Make It the Biggest Release in Years - Desktop Publishing Tips"
[8]: https://www.linuxencaja.net/en/debian-13-arrives-with-important-new-features-for-linux-users-discover-the-innovations-of-trixie/?utm_source=chatgpt.com "Standing Trixie: Debian 13 revolutionizes the Linux experience with its new features"
[9]: https://www.debian.org/releases/trixie/release-notes/whats-new.ru.html?utm_source=chatgpt.com "2. Что нового в Debian 13 — документация release-notes"
[10]: https://itsfoss.gitlab.io/blog/debian-13-to-ship-with-kde-plasma-636-desktop-environment/?utm_source=chatgpt.com "Debian 13 to Ship with KDE Plasma 6.3.6 Desktop Environment :: IT'S FOSS — Practical Linux & Open Source Guides, Tutorials & Fixes — Free Knowledge. No Paywalls."
[11]: https://systemadministration.net/debian-13-whats-new-in-the-latest-release/?utm_source=chatgpt.com "Debian 13: What's new in the latest release - System Administration"
[12]: https://www.reddit.com/r/debian/comments/1gchmey?utm_source=chatgpt.com "Debian 11 still usable/supported?"
[13]: https://www.reddit.com/r/debian/comments/1jo3tsr?utm_source=chatgpt.com "Debian 12 KDE vs Debian 13 KDE --> Any huge differences?"
