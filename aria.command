#!/bin/bash
# ===========================================================================
#  Aria - one-click launcher for macOS (Apple Silicon and Intel)
#
#  Double-click this file in Finder. The first time macOS may say it is from an
#  unidentified developer: right-click it, choose Open, then Open again.
#
#    - uses Aria next to this file, or downloads it into ~/Aria
#    - starts Docker Desktop (asks you to install it if it's missing)
#    - creates the settings file (.env) with secure random secrets
#    - offers free local AI (Ollama) once, so you can chat without an API key
#    - builds and starts Aria, then opens http://localhost:3000
#
#  From Terminal:  ./aria.command [stop | logs | status | update]
# ===========================================================================
set -u

REPO_ZIP="https://github.com/siv151992-lang/MY-AI/archive/refs/heads/main.zip"
URL="http://localhost:3000"
CMD="${1:-}"

say()  { printf '%s\n' "$*"; }
pause() { if [ -t 0 ]; then printf '\nPress Enter to close this window... '; read -r _ || true; fi; }
fail() { say ""; say "[X] $*"; pause; exit 1; }

# Docker Desktop puts its command-line tools here; Finder-launched shells may not have them on PATH
export PATH="$PATH:/usr/local/bin:/opt/homebrew/bin:$HOME/.docker/bin:/Applications/Docker.app/Contents/Resources/bin"

# --- Where is the project? Next to this file, or in ~/Aria -------------------
HERE="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$HERE/docker-compose.yml" ]; then PROJECT="$HERE"; else PROJECT="$HOME/Aria"; fi

download() {
  say "[*] Downloading the latest Aria into $PROJECT ..."
  tmp="$(mktemp -d)"
  curl -fL --retry 5 --retry-delay 3 -o "$tmp/aria.zip" "$REPO_ZIP" || fail "Download failed. Check your internet connection and try again."
  unzip -q "$tmp/aria.zip" -d "$tmp/src" || fail "The download was damaged. Try again."
  src="$(find "$tmp/src" -mindepth 1 -maxdepth 1 -type d | head -n 1)"
  [ -n "$src" ] || fail "The download was empty."
  mkdir -p "$PROJECT"
  # Copy the code over. The download never contains .env, so your settings are kept.
  rm -f "$src/.env"
  cp -R "$src/." "$PROJECT/" || fail "Could not copy the files into $PROJECT."
  chmod +x "$PROJECT/aria.command" 2>/dev/null || true
  rm -rf "$tmp"
  say "[*] Aria files are in $PROJECT"
}

if [ "$CMD" = "update" ] || [ ! -f "$PROJECT/docker-compose.yml" ]; then download; fi
cd "$PROJECT" || fail "Can't open $PROJECT"

# --- Docker must be installed and running -----------------------------------
if ! command -v docker >/dev/null 2>&1 && [ ! -d /Applications/Docker.app ]; then
  say "[X] Docker Desktop is not installed. It is needed to run Aria."
  say "    Opening the download page: install it (choose Apple chip or Intel chip), start it once, then run this file again."
  open "https://www.docker.com/products/docker-desktop/" 2>/dev/null || true
  pause; exit 1
fi
if ! docker info >/dev/null 2>&1; then
  say "[*] Starting Docker Desktop..."
  open -a Docker 2>/dev/null || say "[!] Please start Docker Desktop from your Applications folder."
  say "[*] Waiting for Docker to be ready. This can take a minute or two..."
  tries=0
  until docker info >/dev/null 2>&1; do
    tries=$((tries + 1))
    [ "$tries" -ge 80 ] && fail "Docker did not start within 4 minutes. Open Docker Desktop, wait until it says it is running, then try again."
    sleep 3
  done
fi
if docker compose version >/dev/null 2>&1; then DC="docker compose"; else DC="docker-compose"; fi

case "$CMD" in
  stop)   $DC down && say "[OK] Aria stopped. Your chats, files and settings are kept."; exit 0 ;;
  logs)   exec $DC logs -f --tail 200 ;;
  status) $DC ps; exit 0 ;;
  ""|update) ;;
  *) fail "Unknown command \"$CMD\". Use: ./aria.command [stop | logs | status | update]" ;;
esac

# --- First run: create .env with random secrets ------------------------------
set_value() {  # set_value KEY VALUE  (works with the BSD sed on macOS and GNU sed alike)
  sed "s|^$1=.*|$1=$2|" .env > .env.tmp && mv .env.tmp .env
}
if [ ! -f .env ]; then
  say "[*] First run: creating your settings file .env with secure random secrets..."
  cp .env.example .env || fail "Could not create .env"
  set_value JWT_SECRET "$(openssl rand -hex 32)"
  set_value SANDBOX_TOKEN "$(openssl rand -hex 32)"
  chmod 600 .env
fi
grep -q '^JWT_SECRET=change-me' .env && fail "JWT_SECRET in .env is still the placeholder. Delete $PROJECT/.env and run this file again."

# --- Free local AI (Ollama): chat without an API key. Asked once. -------------
ollama_bin() {
  if command -v ollama >/dev/null 2>&1; then command -v ollama
  elif [ -x /Applications/Ollama.app/Contents/Resources/ollama ]; then echo /Applications/Ollama.app/Contents/Resources/ollama
  fi
}
offer_local_ai() {
  local bin; bin="$(ollama_bin)"
  if [ -z "$bin" ]; then
    [ -f .aria-local-ai-asked ] && return 0
    grep -Eq '^(ANTHROPIC|OPENAI)_API_KEY=.' .env && return 0
    echo asked > .aria-local-ai-asked
    say ""
    say "[?] Aria can chat for free with AI that runs on this Mac (Ollama) - no API key, no account."
    say "    It needs about 8 GB of memory and downloads about 3 GB once. You can skip this and paste an API key later."
    printf '    Install free local AI now? [y/N] '
    read -r answer || answer=""
    case "$answer" in y|Y|yes|YES) ;; *) return 0 ;; esac
    if command -v brew >/dev/null 2>&1; then
      say "[*] Installing Ollama with Homebrew..."
      brew install ollama && brew services start ollama
    else
      say "[*] Opening the Ollama download page. Install it, open it once, then run this file again."
      open "https://ollama.com/download/mac" 2>/dev/null || true
      return 0
    fi
    bin="$(ollama_bin)"
    [ -n "$bin" ] || { say "[!] Ollama doesn't seem to be installed. You can install it later from https://ollama.com/download"; return 0; }
  fi
  # Make sure the Ollama server is running, then download a model if none is installed yet
  if ! "$bin" list >/dev/null 2>&1; then
    (open -a Ollama 2>/dev/null || nohup "$bin" serve >/dev/null 2>&1 &) ; sleep 5
  fi
  if [ "$("$bin" list 2>/dev/null | tail -n +2 | grep -c .)" -eq 0 ] && [ ! -f .aria-local-ai-model ]; then
    echo llama3.2:3b > .aria-local-ai-model
    say "[*] Downloading the free AI model llama3.2:3b (about 2 GB, once)..."
    "$bin" pull llama3.2:3b || { rm -f .aria-local-ai-model; say "[!] The model download didn't finish. You can retry from Aria's chat screen (Download and use)."; }
  fi
}
if [ -t 0 ] || [ -n "$(ollama_bin)" ]; then offer_local_ai; fi

# --- Build and start (retries: most failures are interrupted downloads) ------
say "[*] Starting Aria. The first time this downloads and builds everything and can take 5-15 minutes..."
if ! $DC up -d --build; then
  say ""; say "[!] The build failed - usually a slow or interrupted download. Trying again in 10 seconds..."
  sleep 10
  if ! { $DC build && $DC up -d; }; then
    say ""; say "[!] Still failing. Trying one last time, one image at a time..."
    { $DC build backend && $DC build sandbox && $DC build frontend && $DC up -d; } \
      || fail "Docker could not build Aria. This is usually the internet connection: check it and run this file again. Steps that already finished are kept, so the next try is faster."
  fi
fi

say "[*] Waiting for Aria to answer on $URL ..."
tries=0
until curl -fs -o /dev/null "$URL/login"; do
  tries=$((tries + 1))
  [ "$tries" -ge 90 ] && fail "Aria did not respond within 3 minutes. It may still be starting: try $URL in a minute, or run ./aria.command logs"
  sleep 2
done

say ""
say "[OK] Aria is running at $URL"
say "     First time? Create your account, then connect free local AI or paste an API key on the chat screen."
say "     To stop it: ./aria.command stop   (in $PROJECT)"
open "$URL" 2>/dev/null || true
pause
