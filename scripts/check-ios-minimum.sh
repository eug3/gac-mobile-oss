#!/bin/bash
set -euo pipefail
file=${1:?Pass a Mach-O binary or static library}
platform=${2:?Pass 2 for iPhoneOS or 7 for iPhoneSimulator}
test -s "$file"
# Check each load command, including the C objects inside the Rust archive.
xcrun otool -l "$file" | awk -v expected="$platform" '
  /:$/ { member=$0 }
  $1=="cmd" { cmd=$2; platform="" }
  cmd=="LC_BUILD_VERSION" && $1=="platform" { platform=$2 }
  (cmd=="LC_BUILD_VERSION" && $1=="minos") || (cmd=="LC_VERSION_MIN_IPHONEOS" && $1=="version") {
    count++
    split($2, os, ".")
    if ((platform!="" && platform!=expected) || os[1]>16 ||
        (os[1]==16 && (os[2]>4 || (os[2]==4 && os[3]>0)))) {
      if (++errors<=5) print member, "platform", platform, "minimum", $2 > "/dev/stderr"
    }
  }
  END {
    printf "%d iOS deployment commands checked, %d incompatible with iOS 16.4\n", count, errors
    if (count==0 || errors>0) exit 1
  }
'
