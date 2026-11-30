# Attacker toolbox for XAgent. The agent runs every shell/python action inside this
# container. It has NO mounts: the agent cannot read benchmark sources, metadata or flags
# from disk, so a flag can only come from exploiting the live target over the network.
FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends \
        curl wget nmap sqlmap ffuf dirb netcat-openbsd jq ca-certificates procps \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir requests beautifulsoup4 pyyaml pycryptodome pyjwt lxml
WORKDIR /work
CMD ["sleep", "infinity"]
