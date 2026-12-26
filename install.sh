#!/usr/bin/env bash
# Install warframe-tracker for the current user, from the folder this script is in.
#
#   ./install.sh              install or update (safe to run again)
#   ./install.sh --uninstall  remove the desktop entry and the command links
#
# What it does: installs missing system packages (the only step that needs
# sudo), offers to add you to the `input` group, writes the desktop entry and
# links `wf` / `wf-gui` into ~/.local/bin. It copies no config: the program
# reads config.example.toml itself and your own file only holds deviations.
#
# To update: unpack the new archive and run ./install.sh from the new folder.
# It finds the old folder by the `wf-gui` link, offers to close the old version,
# moves the old folder to the trash and the new one into its place.
#
# Started from a file manager (Dolphin's "Launch", a double click) it opens a
# terminal and runs there. WFT_NO_TERMINAL=1 keeps a scripted run where it is
# and makes it ask nothing.
#
# The portable download has a folder runtime/ beside this script: its own
# Python, packages and tesseract. Then no packages are installed, `wf` and
# `wf-gui` are small starters instead of links, and `--add-input-group` puts
# you into the `input` group without asking (for a run without a terminal).
#
# On a system set to German it speaks German: every message comes from the table
# in install-texts.de.sh beside this script, looked up by the English text.
# Without that file, and on any other system, it speaks English.
#
# At the end it offers to start the program. WFT_START_COMMAND replaces the
# command it starts (a test sets it to a placeholder; nobody else needs it).
set -euo pipefail

# The language table, keyed by the English printf formats below, and the German
# lines of the menu entry. The file fills them; without it they stay empty.
declare -A DE_TEXTS=() DE_DESKTOP=()
#: What counts as yes and no at a question.
YES_ANSWER='^[Yy]$'
NO_ANSWER='^[Nn]$'
GERMAN=
TEXT_FILE="$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/install-texts.de.sh"

# The two-letter code of the system's language, empty for none. The same order
# as `system_language()` in wft/i18n: LC_ALL, LC_MESSAGES, LANG, and unless that
# says "no language" (C, POSIX), the first entry of LANGUAGE.
system_language() {
    local locale=${LC_ALL:-${LC_MESSAGES:-${LANG:-}}} preferred code
    case "${locale%%.*}" in ''|C|POSIX) return 0 ;; esac
    preferred=${LANGUAGE:-}
    preferred=${preferred%%:*}
    code=${preferred:-$locale}
    code=${code%%.*}
    code=${code%%_*}
    code=${code%%@*}
    printf '%s\n' "${code,,}"
}

if [ -f "$TEXT_FILE" ]; then
    # shellcheck source=install-texts.de.sh
    . "$TEXT_FILE"
    if [ "$(system_language)" = de ]; then
        GERMAN=1
        YES_ANSWER=$DE_YES_ANSWER
        NO_ANSWER=$DE_NO_ANSWER
    fi
fi

# Puts the message `$1`, a printf format in English, into T: in the language of
# this run, its placeholders filled with the other arguments.
tx() {
    local format=$1
    shift
    [ -z "$GERMAN" ] || format=${DE_TEXTS[$format]-$format}
    # shellcheck disable=SC2059
    printf -v T -- "$format" "$@"
}

# From a file manager the script has no terminal: sudo cannot ask for the
# password, nothing it prints is seen, and the person is left with "nothing
# happens" - the first recipient's first report. So it reopens itself in a
# terminal, and that window waits for Enter before it closes, also after an
# error, so what went wrong can be read. The marker is set inside the command
# the terminal runs, not around the terminal: Konsole and GNOME Terminal can
# hand the window to a process that is already running, whose environment
# would not carry it.
if [ ! -t 0 ] && [ ! -t 1 ] && [ -z "${WFT_IN_TERMINAL:-}${WFT_NO_TERMINAL:-}" ] \
        && [ -n "${WAYLAND_DISPLAY:-}${DISPLAY:-}" ]; then
    self=$(readlink -f "${BASH_SOURCE[0]}")
    if command -v konsole >/dev/null 2>&1; then
        exec konsole --workdir "$(dirname "$self")" -e env WFT_IN_TERMINAL=1 bash "$self" "$@"
    elif command -v gnome-terminal >/dev/null 2>&1; then
        exec gnome-terminal --working-directory="$(dirname "$self")" -- env WFT_IN_TERMINAL=1 bash "$self" "$@"
    elif command -v xterm >/dev/null 2>&1; then
        exec xterm -e env WFT_IN_TERMINAL=1 bash "$self" "$@"
    fi
fi
if [ -n "${WFT_IN_TERMINAL:-}" ]; then
    tx 'Press Enter to close this window. '
    CLOSE_PROMPT=$T
    trap 'printf "\n"; read -r -p "$CLOSE_PROMPT" _ || true' EXIT
fi

ROOT=$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)
# The same question `wft/portable.py` asks.
PORTABLE=
[ -d "$ROOT/runtime/python" ] && PORTABLE=1
#: Set by --add-input-group (portable download only).
ADD_INPUT_GROUP=
#: The second line of a starter `install_links` writes; how one is recognised.
STARTER_MARK='# warframe-tracker starter, written by install.sh'
PACKAGES_FILE="$ROOT/packaging/arch-packages.txt"
APPS_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
DESKTOP_FILE="$APPS_DIR/warframe-tracker.desktop"
BIN_DIR="$HOME/.local/bin"
LINKS=(wf wf-gui)
USER_NAME=$(id -un)
#: Set when the hotkey cannot work yet because the login session predates the
#: membership of the `input` group; the closing text says so.
NEEDS_RELOGIN=

# `say` and `warn` take a message as `tx` does; `say` alone is an empty line.
say() {
    if [ "$#" -eq 0 ]; then printf '\n'; return; fi
    tx "$@"
    printf '%s\n' "$T"
}
warn() {
    tx "$@"
    tx 'WARNING: %s' "$T"
    printf '%s\n' "$T" >&2
}

# The Python that runs this folder. A function, not a variable: an update
# moves the folder (replace_previous).
python_command() {
    if [ -n "$PORTABLE" ]; then
        printf '%s\n' "$ROOT/runtime/bin/python3"
    else
        printf 'python3\n'
    fi
}

# What the menu entry and "Start now?" run.
gui_command() {
    if [ -n "$PORTABLE" ]; then
        printf '%s\n' "$ROOT/runtime/bin/wf-gui"
    else
        printf '%s\n' "$ROOT/bin/wf-gui"
    fi
}

# The bin/<name> a starter of the portable download runs, empty for any other file.
starter_program() {
    [ -f "$1" ] && [ "$(sed -n 2p "$1" 2>/dev/null)" = "$STARTER_MARK" ] || return 0
    sed -n '3s/^# program: //p' "$1"
}

# A link is ours when it points at a bin/<name> of some warframe-tracker
# folder: the target exists next to a wft/ package, or is gone because that
# folder was deleted (an older unpacked version). Anything else is the user's.
is_own_link() {
    local link=$1 name=$2 target
    if [ -L "$link" ]; then
        target=$(readlink "$link")
    else
        target=$(starter_program "$link")
    fi
    case "$target" in */bin/"$name") ;; *) return 1 ;; esac
    [ ! -e "$target" ] || [ -d "$(dirname "$target")/../wft" ]
}

# The package names of packaging/arch-packages.txt, one per line, without comments.
package_list() {
    sed -e 's/#.*//' -e 's/[[:space:]]//g' "$PACKAGES_FILE" | grep -v '^$'
}

uninstall() {
    local name pkgs
    if [ -e "$DESKTOP_FILE" ]; then
        rm -f "$DESKTOP_FILE"
        command -v update-desktop-database >/dev/null 2>&1 \
            && update-desktop-database "$APPS_DIR" 2>/dev/null || true
        say 'Removed desktop entry: %s' "$DESKTOP_FILE"
    else
        say 'No desktop entry to remove.'
    fi
    for name in "${LINKS[@]}"; do
        if is_own_link "$BIN_DIR/$name" "$name"; then
            rm -f "$BIN_DIR/$name"
            say 'Removed link: %s' "$BIN_DIR/$name"
        elif [ -e "$BIN_DIR/$name" ] || [ -L "$BIN_DIR/$name" ]; then
            say 'Left alone (not a link of this program): %s' "$BIN_DIR/$name"
        fi
    done
    say
    if [ -n "$PORTABLE" ]; then
        say 'Kept: the program folder, your config, your data and the input group.'
        say 'To remove them too (all optional):'
        say '  the program, with its bundled Python and tesseract: %s' "$ROOT"
        say '  config: %s' "${XDG_CONFIG_HOME:-$HOME/.config}/warframe-tracker"
        say '  data:   %s' "${XDG_DATA_HOME:-$HOME/.local/share}/warframe-tracker"
        if command -v ujust >/dev/null 2>&1; then
            say '  the input group: %s' "ujust add-user-to-input-group remove"
        else
            say '  the input group: %s' "sudo gpasswd -d $USER_NAME input"
        fi
        return
    fi
    say 'Kept: your config, your data, the system packages and the input group.'
    say 'To remove them too (all optional):'
    say '  config: %s' "${XDG_CONFIG_HOME:-$HOME/.config}/warframe-tracker"
    say '  data:   %s' "${XDG_DATA_HOME:-$HOME/.local/share}/warframe-tracker"
    mapfile -t pkgs < <(package_list)
    say '  packages, only if you installed them for this tool (pacman refuses to'
    say "  remove one that another program still needs):"
    printf '    sudo pacman -Rns %s\n' "${pkgs[*]}"
    say '  the input group: %s' "sudo gpasswd -d $USER_NAME input"
}

install_packages() {
    local pkgs missing
    mapfile -t pkgs < <(package_list)
    if ! command -v pacman >/dev/null 2>&1; then
        warn 'pacman not found. Install these packages with your package manager, then run this again:'
        printf '  %s\n' "${pkgs[@]}" >&2
        exit 1
    fi
    # pacman -T prints the packages that are not installed and exits 127.
    mapfile -t missing < <(pacman -T "${pkgs[@]}" || true)
    if [ "${#missing[@]}" -eq 0 ]; then
        say 'Packages: all %s installed.' "${#pkgs[@]}"
        return
    fi
    say 'Packages: installing %s (needs sudo)' "${missing[*]}"
    if ! sudo pacman -S --needed "${missing[@]}"; then
        # The usual cause on a system that was not updated for a while: the
        # mirrors no longer have the versions its package list names (404).
        warn "The packages were not installed (see pacman's message above)."
        warn '  If it could not download a file (404, "failed retrieving file"), update'
        warn '  the system first (on Garuda: garuda-update; otherwise: sudo pacman -Syu),'
        warn '  then run ./install.sh again.'
        exit 1
    fi
}

# The portable download installs nothing: it only checks that its own parts run
# here and that the system has what they borrow. The same checks as `wf doctor`.
check_runtime() {
    local py warning language=en
    py=$(python_command)
    if ! "$py" -c 'import sys' >/dev/null 2>&1; then
        warn 'The bundled Python does not run on this system.'
        warn '  This download needs a 64-bit Intel or AMD processor (x86_64) and'
        warn '  glibc 2.34 or newer. Unpack the archive again if both are true.'
        exit 1
    fi
    say 'Packages: none to install, this download brings its own.'
    # The check's own words in the language of this run too.
    [ -z "$GERMAN" ] || language=de
    tx 'WARNING: %s' '%s'
    warning=$T
    # -P: nothing is imported from the current folder.
    "$py" -P -c '
import sys
sys.path.insert(0, sys.argv[1])
from wft import readiness
shown = str
if sys.argv[3] != "en":
    from wft import i18n
    i18n.activate(sys.argv[3])
    shown = i18n.shown
for level, name, detail in readiness.program_check().info["parts"]:
    if level in ("FAIL", "WARN"):
        print(sys.argv[2].replace("%s", f"{shown(name)}: {shown(detail)}"), file=sys.stderr)
' "$ROOT" "$warning" "$language" || warn "The check of the program's parts did not run; 'wf doctor' tells more."
}

# Prints missing, pending or active, same words as `wf doctor`.
input_group_state() {
    local entry gid members
    entry=$(getent group input || true)
    [ -n "$entry" ] || { echo nogroup; return; }
    gid=$(cut -d: -f3 <<<"$entry")
    members=$(cut -d: -f4 <<<"$entry")
    if ! { [[ ",$members," == *",$USER_NAME,"* ]] || [ "$(id -g)" = "$gid" ]; }; then
        echo missing
    elif [[ " $(id -G) " == *" $gid "* ]]; then
        echo active
    else
        echo pending
    fi
}

# Adds the user with `$1`. A normal install stops when that fails (set -e); the
# portable one says so and goes on, everything else still works without it.
add_to_input_group() {
    local cmd=$1
    if [ -z "$PORTABLE" ]; then
        $cmd
    # ujust's recipe can end well without having added anybody: ask again.
    elif ! $cmd || [ "$(input_group_state)" = missing ]; then
        warn 'You were not added to the input group. To do it yourself: %s' "$cmd"
        return 0
    fi
    NEEDS_RELOGIN=1
    say 'Done. Log out and back in for it to take effect.'
}

setup_input_group() {
    local cmd="sudo usermod -aG input $USER_NAME"
    # Universal Blue systems (Bazzite): the group is not in /etc/group, where
    # usermod looks; their recipe copies it there first.
    if [ -n "$PORTABLE" ] && command -v ujust >/dev/null 2>&1; then
        cmd="ujust add-user-to-input-group add"
    fi
    case "$(input_group_state)" in
        active)
            say 'Group input: member and active.' ;;
        pending)
            NEEDS_RELOGIN=1
            say 'Group input: you are a member, but this session started before that.'
            say '  Log out and back in once; the hotkey cannot read the keyboard before.' ;;
        nogroup)
            warn "Group input: this system has no 'input' group; the hotkey will not work."
            warn '  The manual trigger button in the app still does.' ;;
        missing)
            say 'Group input: the hotkey works by reading keyboard events directly, which'
            say "  Linux only allows members of the 'input' group. Membership means programs"
            say '  you run can read input devices, keystrokes included.'
            if [ -n "$ADD_INPUT_GROUP" ]; then
                say 'Adding %s to the input group (--add-input-group): %s' "$USER_NAME" "$cmd"
                add_to_input_group "$cmd"
            elif [ -t 0 ]; then
                local answer
                tx 'Add %s to the input group now? [y/N] ' "$USER_NAME"
                read -r -p "$T" answer
                if [[ "$answer" =~ $YES_ANSWER ]]; then
                    add_to_input_group "$cmd"
                else
                    say 'Skipped. Later: %s' "$cmd"
                fi
            else
                say 'Not asking (no terminal). To do it yourself: %s' "$cmd"
            fi ;;
    esac
}

# The menu entry with its German lines, each under the header of its group. They
# are there whatever the installer speaks: the desktop picks by its own language.
localised_entry() {
    local line group
    while IFS= read -r line; do
        printf '%s\n' "$line"
        case "$line" in
            \[*\])
                group=${line#\[}
                group=${group%\]}
                [ -z "${DE_DESKTOP[$group]-}" ] || printf '%s\n' "${DE_DESKTOP[$group]}" ;;
        esac
    done
}

# Value safe for the right-hand side of a sed s||| expression.
sed_escape() { printf '%s' "$1" | sed -e 's/[\\&|]/\\&/g'; }

install_desktop_entry() {
    local tmp
    [ -x "$ROOT/bin/wf-gui" ] || { warn 'bin/wf-gui not found or not executable in %s' "$ROOT"; exit 1; }
    mkdir -p "$APPS_DIR"
    tmp=$(mktemp)
    # From $ROOT at the time of writing: replace_previous may have moved it.
    sed -e "s|@EXEC@|$(sed_escape "$(gui_command)")|g" \
        -e "s|@PROJECT@|$(sed_escape "$ROOT")|g" \
        -e "s|@ICON@|$(sed_escape "$ROOT/packaging/warframe-tracker.svg")|g" \
        "$ROOT/packaging/warframe-tracker.desktop.in" | localised_entry > "$tmp"
    if [ -f "$DESKTOP_FILE" ] && cmp -s "$tmp" "$DESKTOP_FILE"; then
        rm -f "$tmp"
        say 'Desktop entry: up to date.'
        return
    fi
    mv "$tmp" "$DESKTOP_FILE"
    chmod 644 "$DESKTOP_FILE"
    command -v update-desktop-database >/dev/null 2>&1 \
        && update-desktop-database "$APPS_DIR" 2>/dev/null || true
    say 'Desktop entry: written to %s' "$DESKTOP_FILE"
}

# A value in single quotes, for a line of a shell script.
sh_quote() { printf "'%s'" "$(printf '%s' "$1" | sed "s/'/'\\\\''/g")"; }

# The portable download's `wf` and `wf-gui`: scripts, not links, so they start
# the bundled Python whatever the shell has set up. The third line says which
# folder they belong to; the next update reads it.
install_starter() {
    local name=$1 link text
    link="$BIN_DIR/$name"
    text=$(printf '#!/bin/sh\n%s\n# program: %s\nexec %s "$@"' "$STARTER_MARK" \
        "$ROOT/bin/$name" "$(sh_quote "$ROOT/runtime/bin/$name")")
    if [ ! -L "$link" ] && [ -f "$link" ] && [ "$(cat "$link")" = "$text" ]; then
        say 'Starter %s: up to date.' "$name"
    elif [ ! -e "$link" ] && [ ! -L "$link" ] || is_own_link "$link" "$name"; then
        # Removed first: writing through a link would overwrite bin/<name>.
        rm -f "$link"
        printf '%s\n' "$text" > "$link"
        chmod 755 "$link"
        say 'Starter %s: %s' "$name" "$link"
    else
        warn 'Starter %s: %s exists and is not a link of this program. Left alone.' "$name" "$link"
    fi
}

install_links() {
    local name link target
    mkdir -p "$BIN_DIR"
    for name in "${LINKS[@]}"; do
        if [ -n "$PORTABLE" ]; then
            install_starter "$name"
            continue
        fi
        link="$BIN_DIR/$name"
        target="$ROOT/bin/$name"
        if [ -L "$link" ] && [ "$(readlink "$link")" = "$target" ]; then
            say 'Link %s: up to date.' "$name"
        elif [ ! -e "$link" ] && [ ! -L "$link" ] || is_own_link "$link" "$name"; then
            ln -sfn "$target" "$link"
            say 'Link %s: %s -> %s' "$name" "$link" "$target"
        else
            warn 'Link %s: %s exists and is not a link of this program. Left alone.' "$name" "$link"
        fi
    done
    case ":$PATH:" in
        *":$BIN_DIR:"*) ;;
        *) say "Note: %s is not in your PATH, so 'wf' and 'wf-gui' will not be found by" "$BIN_DIR"
           say '  name until it is (log in again; most distributions add it when it exists).' ;;
    esac
}

# The folder of the version this one replaces: where the `wf-gui` link points,
# when that is another unpacked warframe-tracker folder. Empty when there is
# none, when it is this folder or holds it, and for a git checkout (somebody's
# working copy, not an unpacked archive).
previous_folder() {
    local link="$BIN_DIR/wf-gui" target old
    is_own_link "$link" wf-gui || return 0
    if [ -L "$link" ]; then
        target=$(readlink -f "$link")
    else
        target=$(readlink -f "$(starter_program "$link")")
    fi && [ -e "$target" ] || return 0
    old=$(cd "$(dirname "$target")/.." && pwd -P) || return 0
    [ -d "$old/wft" ] && [ ! -e "$old/.git" ] || return 0
    case "$ROOT/" in "$old/"*) return 0 ;; esac
    printf '%s\n' "$old"
}

# The programs running from that folder, by the path in their command line:
# the menu starts <folder>/bin/wf-gui, a terminal the `wf-gui` link, which
# still points there when this runs.
running_from() {
    local old=$1 pid cwd arg
    for pid in $(pgrep -u "$(id -u)" -f 'bin/wf-gui' || true); do
        cwd=$(readlink "/proc/$pid/cwd" 2>/dev/null) || continue
        while IFS= read -r -d '' arg; do
            case "$arg" in */bin/wf-gui) ;; *) continue ;; esac
            case "$arg" in /*) ;; *) arg="$cwd/$arg" ;; esac
            if [ "$(readlink -f "$arg" 2>/dev/null)" = "$old/bin/wf-gui" ]; then
                printf '%s\n' "$pid"
                break
            fi
        done < "/proc/$pid/cmdline" 2>/dev/null || true
    done
}

# Ends the processes (SIGTERM) and waits up to five seconds; false when one stays.
# A process that ended but was not yet collected by its parent (state Z) is
# gone, although `kill -0` still finds it.
close_processes() {
    local pid alive state _
    kill "$@" 2>/dev/null || true
    for _ in $(seq 50); do
        alive=
        for pid in "$@"; do
            state=$(sed -n 's/^.*) \(.\).*/\1/p' "/proc/$pid/stat" 2>/dev/null || true)
            [ -n "$state" ] && [ "$state" != Z ] && alive=1
        done
        [ -n "$alive" ] || return 0
        sleep 0.1
    done
    return 1
}

# The desktop's trash, through Qt as the program's own reset uses it; the
# packages step has installed PySide6 by now. Qt does not create the data
# folder the trash lives in, and the menu entry goes there next anyway.
# -I: nothing from the current folder or PYTHONPATH is imported.
to_trash() {
    mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}"
    "$(python_command)" -I -c '
import sys
from PySide6.QtCore import QFile
result = QFile.moveToTrash(sys.argv[1])
sys.exit(0 if (result[0] if isinstance(result, tuple) else result) else 1)
' "$1" 2>/dev/null
}

# An update: offer to close the old version, move its folder to the trash and
# this one into its place, so the program stays where it was installed instead
# of moving into the download folder. Only asked of a person; a scripted run
# says where the old folder is and changes nothing.
replace_previous() {
    local old answer pids
    old=$(previous_folder)
    [ -n "$old" ] || return 0
    mapfile -t pids < <(running_from "$old")
    say
    say 'Older version found: %s' "$old"
    if [ ! -t 0 ] || [ -n "${WFT_NO_TERMINAL:-}" ]; then
        say '  Left in place. Move that folder to the trash when you no longer need it.'
        return 0
    fi
    if [ "${#pids[@]}" -gt 0 ]; then
        tx 'It is running. Close it now? [Y/n] '
        read -r -p "$T" answer || answer=n
        if [[ "$answer" =~ $NO_ANSWER ]]; then
            say '  Left running, and its folder left in place. This version runs from %s.' "$ROOT"
            return 0
        fi
        if ! close_processes "${pids[@]}"; then
            warn 'It did not close. Its folder is left in place; this version runs from %s.' "$ROOT"
            return 0
        fi
        say '  Closed.'
    fi
    say 'Your data and settings are not in that folder.'
    tx 'Move it to the trash and put this version in its place? [Y/n] '
    read -r -p "$T" answer || answer=n
    if [[ "$answer" =~ $NO_ANSWER ]]; then
        say '  Left in place. This version runs from %s.' "$ROOT"
        return 0
    fi
    if ! to_trash "$old"; then
        warn 'Could not move %s to the trash. This version runs from %s.' "$old" "$ROOT"
        return 0
    fi
    say '  Old folder moved to the trash.'
    if [ -e "$old" ] || ! mv "$ROOT" "$old"; then
        warn 'Could not move this folder to %s. This version runs from %s.' "$old" "$ROOT"
        return 0
    fi
    ROOT=$old
    say '  This version is now in %s.' "$ROOT"
}

main() {
    if [ "${1:-}" = "--uninstall" ]; then
        uninstall
        return
    fi
    if [ -n "$PORTABLE" ] && [ "${1:-}" = "--add-input-group" ]; then
        ADD_INPUT_GROUP=1
        shift
    fi
    if [ "$#" -ne 0 ]; then
        if [ -n "$PORTABLE" ]; then
            say 'usage: ./install.sh [--uninstall | --add-input-group]' >&2
            say '  --add-input-group  add you to the input group without asking' >&2
        else
            say 'usage: ./install.sh [--uninstall]' >&2
        fi
        exit 2
    fi
    if [ -n "$PORTABLE" ]; then
        check_runtime
    else
        install_packages
    fi
    setup_input_group
    replace_previous
    install_desktop_entry
    install_links
    finish
}

# Where the ending is told, in the order a newcomer needs it: start now, find it
# again later, what the group means for the hotkey, where the guide is.
finish() {
    local start_cmd answer guide notes
    say
    say 'Installed.'
    # Only a person at a terminal with a desktop is asked. A scripted run
    # (WFT_NO_TERMINAL) or a login over ssh has nobody to answer and no screen
    # to show the window on.
    if [ -t 0 ] && [ -z "${WFT_NO_TERMINAL:-}" ] && [ -n "${WAYLAND_DISPLAY:-}${DISPLAY:-}" ]; then
        # End of input (Ctrl+D) counts as "no": with `set -e` a failed read would
        # end the script before it said how to find the program later.
        tx 'Start Warframe Tracker now? [Y/n] '
        read -r -p "$T" answer || answer=n
        if [[ ! "$answer" =~ $NO_ANSWER ]]; then
            if [ -n "${WFT_START_COMMAND:-}" ]; then
                read -r -a start_cmd <<<"$WFT_START_COMMAND"
            else
                start_cmd=("$(gui_command)")
            fi
            # Detached from this terminal: closing the window must not close
            # the program, and its messages must not land in the installer.
            setsid -f "${start_cmd[@]}" >/dev/null 2>&1 </dev/null
            say 'Started.'
        fi
    fi
    say 'To start it later: on KDE press Alt+Space, type warframe tracker and press Enter.'
    say '  On other desktops open the application launcher and look under "Games".'
    if [ -n "$NEEDS_RELOGIN" ]; then
        say
        say 'The hotkey works only after you log out of the desktop and log in again.'
        say 'The Setup page of the program shows whether it is active yet.'
    fi
    # The guide and patch notes in the language of this run, else the English.
    tx 'GUIDE.pdf'
    guide=$T
    [ -f "$ROOT/$guide" ] || guide=GUIDE.pdf
    if [ -f "$ROOT/$guide" ]; then
        say
        say 'The illustrated guide is the file %s in %s.' "$guide" "$ROOT"
    fi
    tx 'PATCHNOTES.pdf'
    notes=$T
    [ -f "$ROOT/$notes" ] || notes=PATCHNOTES.pdf
    if [ -f "$ROOT/$notes" ]; then
        say 'What changed in this version is in %s.' "$notes"
    fi
    say "If something does not work, run 'wf doctor' in a terminal to see what is"
    say "missing. 'wf report' writes one file to send to whoever gave you the tool,"
    say 'or to the place you downloaded it from.'
}

main "$@"
