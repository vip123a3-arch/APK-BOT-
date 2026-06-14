# Docker build environment for CustomApp
# Build image:  docker build -t customapp-apk-builder .
# Build APK:    docker run --rm -v "$(pwd)/output":/output customapp-apk-builder
# APK appears in ./output/ after the run.

FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3.11 python3-pip git unzip wget curl \
    build-essential ccache libssl-dev libffi-dev \
    libsqlite3-dev zlib1g-dev openjdk-17-jdk \
    autoconf libtool pkg-config cmake ninja-build \
    && rm -rf /var/lib/apt/lists/*

RUN pip3 install --upgrade pip && \
    pip3 install buildozer python-for-android cython

WORKDIR /app
COPY CustomApp/ /app/

RUN buildozer android debug 2>&1 | tee /build.log; \
    ls bin/*.apk 2>/dev/null && echo "APK_OK" || echo "APK_FAIL"

CMD sh -c 'if ls bin/*.apk 2>/dev/null; then \
        cp bin/*.apk /output/ && echo "✅ APK copied to /output/"; \
    else \
        echo "❌ Build failed. Last 40 lines:"; tail -40 /build.log; \
    fi'
