#!/bin/sh
# Download the WFH Research monthly time-series workbook into archive/.
# The file name changes with each monthly update; the snapshot used is
# https://wfhresearch.com/wp-content/uploads/2026/12/WFHtimeseries_monthly.xlsx (linked from https://wfhresearch.com/data/).
set -e
cd "$(dirname "$0")/.."
curl -sfL -A "DataHub (datahub.io)" -o archive/WFHtimeseries_monthly.xlsx \
  https://wfhresearch.com/wp-content/uploads/2026/12/WFHtimeseries_monthly.xlsx
