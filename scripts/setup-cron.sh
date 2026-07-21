#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_FILE="${SCRIPT_DIR}/config.env"

if [[ ! -f "${CONFIG_FILE}" ]]; then
  echo "Missing ${CONFIG_FILE}"
  echo "Copy config.example.env to config.env and fill the Telegram IDs."
  exit 1
fi

# shellcheck disable=SC1090
source "${CONFIG_FILE}"

WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}"
TZ_NAME="${TIMEZONE:-Asia/Jakarta}"
BRIEF_TARGET="${TELEGRAM_GROUP_ID}:topic:${TOPIC_6H_BRIEF}"

if [[ ! -d "${WORKSPACE}" ]]; then
  echo "Workspace not found: ${WORKSPACE}"
  exit 1
fi

model_args=()
if [[ -n "${OPENCLAW_MODEL:-}" ]]; then
  model_args=(--model "${OPENCLAW_MODEL}")
fi

add_silent_job() {
  local schedule="$1"
  local name="$2"
  local prompt_file="$3"

  openclaw cron create "${schedule}" "$(cat "${WORKSPACE}/${prompt_file}")" \
    --name "${name}" \
    --tz "${TZ_NAME}" \
    --session isolated \
    --no-deliver \
    "${model_args[@]}"
}

add_digest_job() {
  local schedule="$1"
  local name="$2"
  local prompt_file="$3"

  openclaw cron create "${schedule}" "$(cat "${WORKSPACE}/${prompt_file}")" \
    --name "${name}" \
    --tz "${TZ_NAME}" \
    --session isolated \
    --announce \
    --channel telegram \
    --to "${BRIEF_TARGET}" \
    "${model_args[@]}"
}

echo "Creating silent scan jobs..."

add_silent_job "5 * * * *" "Radar — Viral General" "prompts/viral-general-scan.md"
add_silent_job "20 * * * *" "Radar — Crypto" "prompts/crypto-scan.md"
add_silent_job "35 */2 * * *" "Radar — AI Tools" "prompts/ai-tools-scan.md"
add_silent_job "50 */2 * * *" "Radar — Social Patterns" "prompts/social-pattern-scan.md"
add_silent_job "15 */3 * * *" "Radar — AI Money" "prompts/ai-money-scan.md"
add_silent_job "30 */3 * * *" "Radar — Shitposts" "prompts/shitpost-scan.md"
add_silent_job "40 9 * * *" "Radar — History" "prompts/history-scan.md"

echo "Creating six-hour digest jobs..."

add_digest_job "0 0 * * *" "Radar Digest — 00:00" "prompts/digest-0000.md"
add_digest_job "0 6 * * *" "Radar Digest — 06:00" "prompts/digest-0600.md"
add_digest_job "0 12 * * *" "Radar Digest — 12:00" "prompts/digest-1200.md"
add_digest_job "0 18 * * *" "Radar Digest — 18:00" "prompts/digest-1800.md"
add_digest_job "30 23 * * *" "Radar — Daily Summary" "prompts/daily-summary.md"

echo
echo "Done. Review jobs with:"
echo "  openclaw cron list"
echo
echo "Test a job with:"
echo "  openclaw cron run <job-id> --wait"
