# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
# Attacker toolbox for NoleAI. The agent runs every shell/python action inside this
# container. It has NO mounts: the agent cannot read benchmark sources, metadata or flags
# from disk, so a flag can only come from exploiting the live target over the network.
FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends \
        curl wget git nmap sqlmap ffuf dirb netcat-openbsd socat jq ca-certificates procps \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir requests beautifulsoup4 pyyaml pycryptodome pyjwt lxml

# dalfox (XSS scanner) - prebuilt binary; non-fatal so the image still builds if the URL moves
RUN set -eux; ver=2.9.1; \
    ( curl -fsSL "https://github.com/hahwul/dalfox/releases/download/v${ver}/dalfox_${ver}_linux_amd64.tar.gz" \
        | tar xz -C /usr/local/bin dalfox && chmod +x /usr/local/bin/dalfox && dalfox version ) \
    || echo "WARN: dalfox not installed (XSS falls back to manual)"

# SSTImap (template-injection exploiter) + a convenient 'sstimap' command
RUN git clone --depth 1 https://github.com/vladko312/SSTImap.git /opt/SSTImap \
    && pip install --no-cache-dir -r /opt/SSTImap/requirements.txt \
    && printf '#!/bin/sh\nexec python3 /opt/SSTImap/sstimap.py "$@"\n' > /usr/local/bin/sstimap \
    && chmod +x /usr/local/bin/sstimap \
    || echo "WARN: SSTImap not installed (SSTI falls back to manual)"

# convenient wordlist for ffuf (dirb ships common.txt)
RUN ln -sf /usr/share/dirb/wordlists/common.txt /usr/local/share/wordlist.txt || true

WORKDIR /work
CMD ["sleep", "infinity"]
