# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
# ClusterFuzzLite build image for pain001-loader-mt101 (Python / Atheris).
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:14e5e4959046013b03dd824d214812310842f5850604970781c59c7bdcb4082a

COPY . $SRC/pain001-loader-mt101
WORKDIR $SRC/pain001-loader-mt101
COPY .clusterfuzzlite/build.sh $SRC/build.sh
