#!/usr/bin/env bash
# No process output or untrusted strings are forwarded to the workflow.
case "${1-}" in
  20) label=QUEUE_AUTH_CONTEXT ;;
  21) label=QUEUE_AUTH_DESTINATION ;;
  22) label=QUEUE_AUTH_REPOSITORY ;;
  23) label=QUEUE_AUTH_AUDIENCE ;;
  24) label=QUEUE_AUTH_RELEASE ;;
  25) label=QUEUE_INVENTORY ;;
  26) label=QUEUE_CHECKPOINT_RESTORE ;;
  27) label=QUEUE_MANIFEST_VERIFICATION ;;
  28) label=QUEUE_DATABASE_INTEGRITY ;;
  29) label=QUEUE_AGGREGATE_COMPUTATION ;;
  30) label=QUEUE_VALIDATION ;;
  31) label=QUEUE_UPLOAD ;;
  32) label=QUEUE_READBACK_VERIFICATION ;;
  33) label=QUEUE_RETENTION ;;
  34) label=QUEUE_WORKSPACE ;;
  124|137) label=QUEUE_TIMEOUT ;;
  *) label=QUEUE_INTERNAL ;;
esac
if [[ "${2-}" == scheduled ]]; then
  echo "::warning title=Private queue status::$label"
  exit 0
fi
echo "::error title=Private queue status::$label"
exit 1
