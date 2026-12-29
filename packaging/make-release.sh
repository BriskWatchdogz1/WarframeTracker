#!/usr/bin/env bash
# Build the release tarball from the last commit and prove it works unpacked.
#
#   packaging/make-release.sh              the real build
#   packaging/make-release.sh --retest     the real build, tests run even if
#                                          they already passed on this tree
#   packaging/make-release.sh --dry-run    every step except the tests and the
#                                          hand-over (2-3 minutes); may run on
#                                          a dirty tree and on a version not
#                                          dated yet, never touches dist/
#   packaging/make-release.sh --allow-skips  tests that skipped checks (no screenshots
#                                          or game data) still pass, and the build
#                                          lists them. Automatic in a fresh clone;
#                                          where tests/fixtures/inventory/expected.json
#                                          exists, a skip fails the build.
#
# Produces dist/warframe-tracker.tar.gz, replacing the one before it only once
# every check has passed; dist holds that one archive and nothing else. Nothing is
# uploaded or published. The script refuses to build from a dirty tree (the
# archive is made from HEAD, so uncommitted work would silently be missing),
# checks that wft/whatsnew.toml and PATCHNOTES.md name the same version and date
# (and the German wft/whatsnew.de.toml and PATCHNOTES.de.md the same versions and
# number of lines), runs the tests, makes the guides (pictures of the interface
# from packaging/guide_shots.py in English and German, GUIDE.pdf from
# docs/GUIDE.md and GUIDE.de.pdf from docs/GUIDE.de.md by packaging/build_guide.py;
# none of them is in git, they are made here from the reference data of this
# machine) and PATCHNOTES.pdf and PATCHNOTES.de.pdf from the patch notes, puts the
# four PDFs into the archive (the .md sources and the loose pictures stay out: the
# PDFs hold them, and one document per purpose cannot disagree with a second copy),
# then unpacks the result into a scratch directory and checks what a recipient
# would get: no files meant only for the build, none of this machine's paths or user
# name, a filled-in version stamp, the four PDFs, every picture a guide names made
# and every picture made shown, none of the words in the private word list (in
# text files, in the pictures and on the PDF pages; the German ones are read with
# tesseract's deu+eng), and a first start with empty home that does not crash.
#
# The tests are mandatory for every release. Their result is remembered per git
# tree: after a pass the tree hash (git rev-parse HEAD^{tree}), the time and the
# test list go to ${XDG_CACHE_HOME:-~/.cache}/warframe-tracker/release-tests-passed
# (outside the repository and outside dist). A later run on a clean tree with
# the same hash and the same list does not repeat the 5 minutes of tests; it
# says so. --retest runs them anyway, a failed test run deletes the record.
# A run that had skipped checks is not remembered: it would hide the skips later.
# --dry-run is for finding stale checks in this script early: use it after
# changing the script, the guide or the patch notes, before the real build.
#
# The private word list is a file outside the repository, one word per line, `#`
# for comments: ${WFT_PRIVATE_WORDS:-~/.config/warframe-tracker/release-private-words.txt}.
# Without it a real build stops, unless --without-word-list is given; then, and
# in a dry run, the script says loudly that nothing was checked.
# WFT_GUIDE_DB names another reference database for the pictures (default: the
# one the configuration names; it is only copied, never changed).
set -euo pipefail

TESTS=(test_badges.py test_droptables.py test_inventory_fixtures.py
       test_ranking.py test_riven.py test_release_skip.py test_trading.py test_reward_prices.py test_profile_fetch.py test_picture_fetch.py
       test_reference_update.py test_update_check.py test_report.py test_game_language.py test_portable.py test_i18n.py test_guide_de.py
       test_upgrades.py test_upgrade_prices.py test_upgrade_transfer.py
       test_inventory_write.py test_ui_smoke.py)
# Must match the export-ignore lines in .gitattributes.
EXCLUDED=(docs/GUIDE.md docs/GUIDE.de.md docs/guide docs/guide-de
          docs/UI-LAYOUT.md tests packaging/make-release.sh
          packaging/guide_shots.py packaging/build_guide.py
          packaging/private_words.py packaging/portable .gitattributes
          .gitignore README.md CONTRIBUTING.md SECURITY.md PATCHNOTES.md
          PATCHNOTES.de.md)
PRIVATE_WORDS=${WFT_PRIVATE_WORDS:-$HOME/.config/warframe-tracker/release-private-words.txt}

# -- remembered test result ----------------------------------------------------
tests_record() { printf '%s\n' "${XDG_CACHE_HOME:-$HOME/.cache}/warframe-tracker/release-tests-passed"; }

# Succeeds (and prints the time of the pass) only when the tree is clean, its
# hash equals the recorded one and the test list is the same. Anything else,
# including a missing or garbled record, fails: the tests then run.
tests_already_passed() {
    local record tree rec_tree rec_time rec_tests
    record=$(tests_record)
    [ -f "$record" ] || return 1
    [ -z "$(git status --porcelain)" ] || return 1
    tree=$(git rev-parse 'HEAD^{tree}' 2>/dev/null) || return 1
    rec_tree=$(sed -n 's/^tree=//p' "$record")
    rec_time=$(sed -n 's/^time=//p' "$record")
    rec_tests=$(sed -n 's/^tests=//p' "$record")
    [ "$(grep -c . "$record")" = 3 ] || return 1
    [[ "$rec_tree" =~ ^[0-9a-f]{40,64}$ ]] || return 1
    [ -n "$rec_time" ] || return 1
    [ "$rec_tree" = "$tree" ] || return 1
    [ "$rec_tests" = "${TESTS[*]}" ] || return 1
    printf '%s\n' "$rec_time"
}

tests_record_pass() {
    local record
    record=$(tests_record)
    mkdir -p "$(dirname "$record")"
    printf 'tree=%s\ntime=%s\ntests=%s\n' "$(git rev-parse 'HEAD^{tree}')" \
        "$(date '+%Y-%m-%d %H:%M:%S')" "${TESTS[*]}" >"$record"
}

tests_forget() { rm -f "$(tests_record)"; }

# Whether the build may go on: with the private word list, in a dry run, or when
# the builder said there is none to check against (somebody building the public
# repository for themselves).  $1 = dry run (yes/no), $2 = that switch (yes/no).
word_list_ok() {
    [ -f "$PRIVATE_WORDS" ] || [ "$1" = yes ] || [ "$2" = yes ]
}

# Sourced (by the test of the decisions above), the script only defines the functions.
[ "${BASH_SOURCE[0]}" = "$0" ] || return 0

cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/.."
ROOT=$PWD

RETEST=no
DRY_RUN=no
ALLOW_SKIPS=auto
NO_WORD_LIST=no
for arg in "$@"; do
    case "$arg" in
        --retest) RETEST=yes ;;
        --dry-run) DRY_RUN=yes ;;
        --allow-skips) ALLOW_SKIPS=yes ;;
        --without-word-list) NO_WORD_LIST=yes ;;
        *) printf 'unknown argument: %s (use --dry-run, --retest, --allow-skips or --without-word-list)\n' "$arg" >&2; exit 2 ;;
    esac
done
# Skipped checks fail the run where the material exists. expected.json is the
# marker: it belongs to the checkout that has the screenshots. A fresh clone
# has neither them nor game data and can only report skips.
if [ "$ALLOW_SKIPS" = auto ]; then
    if [ -f tests/fixtures/inventory/expected.json ]; then ALLOW_SKIPS=no; else ALLOW_SKIPS=yes; fi
fi
[ "$RETEST$DRY_RUN" != yesyes ] || { echo "--retest and --dry-run exclude each other" >&2; exit 2; }
# Before the tests: the check that needs the list comes after them.
if ! word_list_ok "$DRY_RUN" "$NO_WORD_LIST"; then
    printf 'FAIL: no private word list at %s\n' "$PRIVATE_WORDS" >&2
    printf '      Create it (WFT_PRIVATE_WORDS names another file), or pass --without-word-list\n' >&2
    printf '      if you build for yourself and have no names to keep out of the archive.\n' >&2
    exit 1
fi
started=$SECONDS

fail() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }
step() { printf '\n== %s\n' "$*"; }

SCRATCH=$(mktemp -d)
# find -delete rather than rm -r: the scratch directory is ours, but a typo in
# a variable must not be able to reach further than the find's start point.
trap 'find "$SCRATCH" -delete 2>/dev/null || true' EXIT

# -- 1. clean tree ---------------------------------------------------------
step "Working tree"
if [ -n "$(git status --porcelain)" ]; then
    if [ "$DRY_RUN" = yes ]; then
        git status --short >&2
        echo "dirty: the dry run builds from HEAD, the uncommitted changes above are NOT in it"
    else
        git status --short >&2
        fail "uncommitted changes; commit them first (the archive is built from HEAD)"
    fi
else
    echo "clean"
fi

# -- 1b. the number ----------------------------------------------------------
# The newest entry of wft/whatsnew.toml is the version this archive carries. It
# needs a date, and PATCHNOTES.md must start with the same number and date. A
# dry run only reports a disagreement: between releases the version is not
# dated yet, and the real build stops here within seconds, before the tests.
step "Version number"
for file in wft/whatsnew.de.toml PATCHNOTES.de.md; do
    [ -f "$file" ] || fail "$file is missing"
done
# Needs no date, so a dry run fails on it too.
python3 -m wft.whatsnew --translations wft/whatsnew.toml PATCHNOTES.md \
    || fail "the German list of releases or patch notes do not match the English ones"
echo "ok  wft/whatsnew.de.toml and PATCHNOTES.de.md match the English versions and lines"
number=$(python3 -c 'from wft import version; print(version.number())')
if python3 -m wft.whatsnew wft/whatsnew.toml PATCHNOTES.md; then
    echo "ok  version $number, dated and the same in PATCHNOTES.md"
elif [ "$DRY_RUN" = yes ]; then
    echo "not dated: wft/whatsnew.toml and PATCHNOTES.md do not agree (above); the real build stops here"
else
    fail "wft/whatsnew.toml and PATCHNOTES.md do not agree (see above)"
fi

# -- 1c. the guide's lists -----------------------------------------------------
# The same check the guide build runs at the end, done here first: a nested
# list python-markdown flattens used to fail the build only after the tests,
# 6 minutes in.
step "Guide text"
python3 -c 'import sys; sys.path.insert(0, "packaging"); import build_guide
from pathlib import Path
build_guide.markdown_to_html(Path("docs/GUIDE.md"))
build_guide.markdown_to_html(Path("PATCHNOTES.md"), contents=False)
build_guide.markdown_to_html(Path("docs/GUIDE.de.md"), language="de")
build_guide.markdown_to_html(Path("PATCHNOTES.de.md"), contents=False, language="de")' \
    || fail "a guide or patch notes file does not survive python-markdown (see above)"
echo "ok  both guides and both patch notes keep their lists"

# -- 2. tests --------------------------------------------------------------
step "Tests"
if [ "$DRY_RUN" = yes ]; then
    echo "tests: not run (dry run)"
elif [ "$RETEST" = no ] && passed_at=$(tests_already_passed); then
    echo "tests: passed on this exact tree at $passed_at, not run again (--retest runs them)"
else
    tests_forget
    tests_start=$SECONDS
    skipped_tests=()
    skipped_total=0
    for t in "${TESTS[@]}"; do
        t_start=$SECONDS
        if ! python3 "tests/$t" >"$SCRATCH/$t.log" 2>&1; then
            tail -n 30 "$SCRATCH/$t.log" >&2
            fail "tests/$t failed"
        fi
        # A test without its material (screenshots, tiles, game data) prints
        # SKIPPED and exits 0. That is not a pass of those checks.
        n_skipped=$(grep -c 'SKIPPED' "$SCRATCH/$t.log" || true)
        if [ "$n_skipped" -gt 0 ]; then
            echo "SKIPPED  $t ($((SECONDS - t_start)) s): $n_skipped skip line(s), not checked"
            grep 'SKIPPED' "$SCRATCH/$t.log" | cut -c1-200 | sed 's/^/           /'
            skipped_tests+=("$t")
            skipped_total=$((skipped_total + n_skipped))
        else
            echo "ok  $t ($((SECONDS - t_start)) s)"
        fi
    done
    if [ "$skipped_total" -gt 0 ]; then
        if [ "$ALLOW_SKIPS" = no ]; then
            fail "$skipped_total skip line(s) in ${#skipped_tests[@]} test(s) (${skipped_tests[*]}): this checkout has the screenshots and game data, so a skip is a missing fixture"
        fi
        echo "WARNING: ${#skipped_tests[@]} of ${#TESTS[@]} tests skipped checks ($skipped_total SKIPPED line(s): ${skipped_tests[*]})."
        echo "         Those checks did NOT run here: this checkout has no screenshots or game data."
        echo "         The checkout that has them runs tests/run_all.py --strict before a release."
        echo "tests: $((${#TESTS[@]} - ${#skipped_tests[@]})) passed in full, ${#skipped_tests[@]} passed with skips, in $((SECONDS - tests_start)) s"
    else
        echo "all ${#TESTS[@]} tests passed in $((SECONDS - tests_start)) s"
        tests_record_pass
    fi
fi

# -- 3. the guide ------------------------------------------------------------
# Made in the scratch directory, not in the working tree: the pictures depend
# on this machine's reference data, so they are not committed, and
# nothing here may leave untracked files behind.
step "Guide"
hash=$(git log -1 --format=%h)
date=$(git log -1 --format=%cd --date=format:%Y-%m-%d)
guide="$SCRATCH/guide"
mkdir -p "$guide/guide" "$guide/guide-de"
cp docs/GUIDE.md docs/GUIDE.de.md PATCHNOTES.md PATCHNOTES.de.md "$guide/"
db_args=()
[ -z "${WFT_GUIDE_DB:-}" ] || db_args=(--source-db "$WFT_GUIDE_DB")
stamp="Release $number, $hash, $date"
# The English set, then the German one: same pictures, same names.
for lang in en de; do
    suffix= folder=guide
    [ "$lang" = en ] || suffix=.de folder=guide-de
    python3 packaging/guide_shots.py --lang "$lang" --out "$guide/$folder" "${db_args[@]}" \
        || fail "packaging/guide_shots.py --lang $lang failed"
    python3 packaging/build_guide.py --lang "$lang" --source "$guide/GUIDE$suffix.md" \
        --out "$guide/GUIDE$suffix.pdf" --stamp "$stamp" \
        || fail "packaging/build_guide.py failed on GUIDE$suffix.md"
    python3 packaging/build_guide.py --lang "$lang" --source "$guide/PATCHNOTES$suffix.md" \
        --out "$guide/PATCHNOTES$suffix.pdf" --stamp "$stamp" --no-contents \
        || fail "packaging/build_guide.py failed on PATCHNOTES$suffix.md"
done
chmod 644 "$guide"/*.pdf "$guide"/guide/*.png "$guide"/guide-de/*.png

# -- 4. archive ------------------------------------------------------------
step "Archive"
# Built and checked in the scratch folder; dist gets it at the very end.
archive="$SCRATCH/warframe-tracker.tar.gz"
# git archive builds the tar (modes, the filled-in stamp); the guide is added
# to that tar before it is compressed, with the commit's time so the archive
# does not depend on when it was built.
plain="$SCRATCH/release.tar"
git archive --format=tar --prefix=warframe-tracker/ -o "$plain" HEAD
tar -rf "$plain" --owner=0 --group=0 --numeric-owner \
    --mtime="$(git log -1 --format=%cI)" --transform 's,^,warframe-tracker/,' \
    -C "$guide" GUIDE.pdf GUIDE.de.pdf PATCHNOTES.pdf PATCHNOTES.de.pdf
gzip -n -c "$plain" > "$archive"
echo "$archive"

# -- 5. what is inside -----------------------------------------------------
step "Archive contents"
unpacked="$SCRATCH/unpacked"
mkdir "$unpacked"
tar -xzf "$archive" -C "$unpacked"
tree="$unpacked/warframe-tracker"

for path in "${EXCLUDED[@]}"; do
    [ ! -e "$tree/$path" ] || fail "excluded path is in the archive: $path"
done
echo "ok  excluded paths are absent"

# The pattern is assembled so that this script does not match itself.
home_prefix="/ho""me/"
hits=$(grep -rIn -F -- "$home_prefix" "$tree" || true)
[ -z "$hits" ] || { printf '%s\n' "$hits" >&2; fail "a home directory path is in the archive"; }
echo "ok  no home directory paths in the archive"

user=${USER:-$(id -un)}
[ -n "$user" ] || fail "cannot determine the user name to look for"
hits=$(grep -rIwn -- "$user" "$tree" || true)
[ -z "$hits" ] || { printf '%s\n' "$hits" >&2; fail "user name '$user' found in the archive"; }
echo "ok  user name does not occur"

stamp_commit=$(sed -n 1p "$tree/wft/release_stamp.txt")
case "$stamp_commit" in
    ''|'$Format'*) fail "wft/release_stamp.txt was not filled in by git archive" ;;
esac
[ "$stamp_commit" = "$hash" ] || fail "stamp says '$stamp_commit', expected '$hash'"
echo "ok  version stamp filled in ($stamp_commit)"

# -- the shipped data of mods and arcanes ------------------------------------
for data in wft/data/curated/upgrades.toml wft/data/upgrade_prices.json; do
    [ -f "$tree/$data" ] || fail "$data is not in the archive"
done
python3 -I - "$tree/wft/data/upgrade_prices.json" <<'PY' || fail "wft/data/upgrade_prices.json cannot be read"
import json
import sys

with open(sys.argv[1], encoding="utf-8") as handle:
    prices = json.load(handle)["prices"]
if prices["rows"]:
    print(f"ok  prices of mods and arcanes in the archive: {len(prices['rows'])} "
          f"rows, written {prices['written_at']}")
else:
    print("WARNING: THE ARCHIVE BRINGS NO PRICES OF MODS AND ARCANES "
          "(wft/data/upgrade_prices.json is empty; wf upgrades write-prices)")
PY

# -- the guides inside the archive -------------------------------------------
for suffix in "" .de; do
    [ -f "$tree/GUIDE$suffix.pdf" ] || fail "GUIDE$suffix.pdf is not in the archive"
    pages=$(pdfinfo "$tree/GUIDE$suffix.pdf" | sed -n 's/^Pages:[[:space:]]*//p')
    [ "${pages:-0}" -gt 1 ] || fail "GUIDE$suffix.pdf has ${pages:-no} page(s), expected more than 1"
    echo "ok  GUIDE$suffix.pdf is in the archive, $pages pages"
    [ -f "$tree/PATCHNOTES$suffix.pdf" ] || fail "PATCHNOTES$suffix.pdf is not in the archive"
    notes_pages=$(pdfinfo "$tree/PATCHNOTES$suffix.pdf" | sed -n 's/^Pages:[[:space:]]*//p')
    [ "${notes_pages:-0}" -ge 1 ] || fail "PATCHNOTES$suffix.pdf has no pages"
    echo "ok  PATCHNOTES$suffix.pdf is in the archive, $notes_pages page(s)"
done

# The pictures live inside the guide PDFs only. Checked where they were made:
# every picture a guide names was made (build_guide.py stops on a missing one
# too), and every picture made is shown - one nobody shows is a wasted shot.
counts=()
for pair in GUIDE.md:guide GUIDE.de.md:guide-de; do
    source=${pair%:*} folder=${pair#*:}
    pictures=$(grep -oE '!\[[^]]*\]\([^)]+\)' "$guide/$source" | sed -E 's/.*\(([^)]+)\)$/\1/' | sort -u)
    [ -n "$pictures" ] || fail "docs/$source names no pictures"
    count=0
    while IFS= read -r picture; do
        [ -f "$guide/$picture" ] || fail "docs/$source names $picture and it was not made"
        count=$((count + 1))
    done <<<"$pictures"
    echo "ok  all $count pictures docs/$source names were made"
    for file in "$guide/$folder"/*.png; do
        grep -qF "$folder/$(basename "$file")" "$guide/$source" \
            || fail "$folder/$(basename "$file") was made and docs/$source does not show it"
    done
    echo "ok  every picture made in $folder/ is shown by docs/$source"
    counts+=("$count")
done

# -- private words -------------------------------------------------------------
# Text files and names, every picture (tesseract) and every page of the PDFs
# (pdftoppm, then tesseract). The list itself is never copied or printed; a hit
# prints the word that was found and where. The user name of this machine is
# looked for as well: the pictures are rendered under another one. The German
# pictures and pages are read with German and English.
step "Private words"
words_checked=no
german_ocr=yes
if [ -f "$PRIVATE_WORDS" ]; then
    python3 packaging/private_words.py --words "$PRIVATE_WORDS" --word "$user" \
        --tree "$tree" --images "$guide/guide" --pdf "$tree/GUIDE.pdf" \
        --pdf "$tree/PATCHNOTES.pdf" \
        || fail "the private word check found something, or could not run (above)"
    ocr_args=(--ocr-lang deu+eng)
    # Read into a variable: `grep -q` on the pipe would end tesseract early,
    # which pipefail takes for a failure.
    ocr_languages=$(tesseract --list-langs 2>&1)
    if ! grep -qx deu <<<"$ocr_languages"; then
        german_ocr=no
        ocr_args=()
        printf '%s\n' "WARNING: tesseract has no German data (tesseract-data-deu)." \
            "         THE GERMAN PICTURES AND PAGES ARE ONLY READ AS ENGLISH: a name with an" \
            "         umlaut can get through." >&2
    fi
    python3 packaging/private_words.py --words "$PRIVATE_WORDS" --word "$user" \
        "${ocr_args[@]}" --images "$guide/guide-de" --pdf "$tree/GUIDE.de.pdf" \
        --pdf "$tree/PATCHNOTES.de.pdf" \
        || fail "the private word check of the German guide found something, or could not run (above)"
    words_checked=yes
    echo "ok  no private word in text files, pictures or PDF pages"
else
    printf '%s\n' "WARNING: no private word list at $PRIVATE_WORDS" \
        "         (set WFT_PRIVATE_WORDS, or create that file: one word per line)." \
        "         NOTHING WAS CHECKED for names in the text, the pictures or the PDFs." >&2
fi

# -- 6. first start --------------------------------------------------------
step "First start (empty home, no network if possible)"
fs="$SCRATCH/firstrun"
mkdir -p "$fs/home" "$fs/config" "$fs/data" "$fs/cache" "$fs/state"
env_args=(HOME="$fs/home" XDG_CONFIG_HOME="$fs/config" XDG_DATA_HOME="$fs/data"
          XDG_CACHE_HOME="$fs/cache" XDG_STATE_HOME="$fs/state"
          QT_QPA_PLATFORM=offscreen)
wrap=()
if unshare -rn true 2>/dev/null; then
    wrap=(unshare -rn)
    echo "network namespace: yes (unshare -rn)"
else
    echo "NOTE: 'unshare -rn' does not work here; first start runs WITH network access"
fi

doctor_out="$SCRATCH/doctor.txt"
doctor_rc=0
env "${env_args[@]}" "${wrap[@]}" "$tree/bin/wf" doctor >"$doctor_out" 2>&1 || doctor_rc=$?
cat "$doctor_out"
if [ "$doctor_rc" -gt 1 ] || grep -q 'Traceback' "$doctor_out"; then
    fail "wf doctor crashed (exit $doctor_rc)"
fi
# The header reads "version 1.2 (abc1234)": the number, then the commit.
head -n 1 "$doctor_out" | grep -qF "version $number ($hash)" \
    || fail "wf doctor header does not show version $number ($hash)"
echo "ok  wf doctor ran (exit $doctor_rc), header shows $number ($hash)"

if ! env "${env_args[@]}" "${wrap[@]}" timeout 300 "$tree/bin/wf-gui" --self-test \
        >"$SCRATCH/selftest.txt" 2>&1; then
    tail -n 30 "$SCRATCH/selftest.txt" >&2
    fail "wf-gui --self-test failed"
fi
echo "ok  wf-gui --self-test exit 0"

# -- hand over ------------------------------------------------------------
if [ "$DRY_RUN" = yes ]; then
    step "Dry run done"
    echo "took $((SECONDS - started)) s; tests and hand-over were skipped, no archive was replaced (dist/ untouched)"
    exit 0
fi
# One archive in dist, always under the same name: which build it is stands in
# PATCHNOTES.pdf, the Settings footer and `wf doctor`, and an older archive
# beside it is only a second number to compare. Replaced only here, so a build
# that fails a check leaves the archive that is out there in place.
mkdir -p "$ROOT/dist"
for old in "$ROOT"/dist/warframe-tracker*.tar.gz; do
    [ -e "$old" ] || continue
    # Say which of the two happened: at the 1.6 build the trash did not take
    # the 1.5.2 archive, and nothing said that it had been deleted instead.
    if gio trash "$old" 2>/dev/null; then
        echo "previous archive moved to the trash: $old"
    else
        rm -f "$old"
        echo "previous archive DELETED, the trash did not take it: $old"
    fi
done
mv "$archive" "$ROOT/dist/warframe-tracker.tar.gz"
archive="$ROOT/dist/warframe-tracker.tar.gz"

# -- done ------------------------------------------------------------------
step "Done"
echo "build:   $hash, $date"
echo "archive: $archive"
echo "size:    $(du -h "$archive" | cut -f1) ($(stat -c %s "$archive") bytes)"
echo "sha256:  $(sha256sum "$archive" | cut -d' ' -f1)"
echo "guides:  GUIDE.pdf and GUIDE.de.pdf, ${counts[0]} and ${counts[1]} pictures; both PATCHNOTES PDFs"
if [ "$words_checked" = yes ] && [ "$german_ocr" = no ]; then
    echo "words:   private word list checked, the German pictures and pages only as English" >&2
elif [ "$words_checked" = yes ]; then
    echo "words:   private word list checked"
else
    echo "words:   NOT CHECKED (no word list)" >&2
fi
