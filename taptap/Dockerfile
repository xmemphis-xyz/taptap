# https://developers.home-assistant.io/docs/add-ons/configuration#add-on-dockerfile
ARG BUILD_FROM=ghcr.io/home-assistant/amd64-base-python:3.13-alpine3.22

# --- Stage 1: build the taptap binary from source -------------------------
FROM rust:1-alpine AS builder
ARG TAPTAP_REPO=https://github.com/litinoveweedle/taptap.git
ARG TAPTAP_REF=71ec0ffd5ce84afbd714fbf39427991563481260
ENV CARGO_PROFILE_RELEASE_STRIP=true
RUN apk add --no-cache git musl-dev
WORKDIR /src
RUN git clone "${TAPTAP_REPO}" . && git checkout "${TAPTAP_REF}"
# Build a fully static musl binary: disable serialport's libudev feature
# (only used for USB metadata when listing ports, opening /dev/tty* works without it)
RUN sed -i 's/^serialport = { version = "4.4", optional = true }$/serialport = { version = "4.4", optional = true, default-features = false }/' Cargo.toml \
    && grep -q 'default-features = false' Cargo.toml \
    && cargo build --release --bin taptap \
    && ./target/release/taptap --help > /dev/null

# --- Stage 2: add-on image -------------------------------------------------
FROM ${BUILD_FROM}

COPY requirements.txt /tmp/requirements.txt
RUN apk add --no-cache --virtual .build-deps build-base \
    && pip3 install --no-cache-dir -r /tmp/requirements.txt \
    && apk del .build-deps \
    && rm /tmp/requirements.txt

COPY --from=builder /src/target/release/taptap /usr/bin/taptap/taptap
COPY rootfs /
RUN chmod a+x /usr/bin/taptap/taptap /etc/services.d/taptap/run /etc/services.d/taptap/finish
