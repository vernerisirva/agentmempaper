#!/usr/bin/env bash
# No process output or untrusted strings are forwarded to the workflow.
case "${1-}" in
  20) label=FINANCE_AUTH_CONTEXT ;;
  21) label=FINANCE_AUTH_DESTINATION ;;
  22) label=FINANCE_AUTH_REPOSITORY ;;
  23) label=FINANCE_AUTH_AUDIENCE ;;
  24) label=FINANCE_AUTH_RELEASE ;;
  25) label=FINANCE_INVENTORY ;;
  26) label=FINANCE_CHECKPOINT_RESTORE ;;
  27) label=FINANCE_MANIFEST_VERIFICATION ;;
  28) label=FINANCE_DATABASE_INTEGRITY ;;
  29) label=FINANCE_AGGREGATE_COMPUTATION ;;
  30) label=FINANCE_VALIDATION ;;
  31) label=FINANCE_UPLOAD ;;
  32) label=FINANCE_READBACK_VERIFICATION ;;
  33) label=FINANCE_RETENTION ;;
  34) label=FINANCE_WORKSPACE ;;
  124|137) label=FINANCE_TIMEOUT ;;
  *) label=FINANCE_INTERNAL ;;
esac
if [[ "${2-}" == scheduled ]]; then
  echo "::warning title=Private finance status::$label"
  exit 0
fi
echo "::error title=Private finance status::$label"
exit 1
