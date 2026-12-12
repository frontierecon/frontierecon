FROM python:3.12.8-slim-bookworm
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg \
    PIP_DISABLE_PIP_VERSION_CHECK=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
ARG APT_MIRROR=https://deb.debian.org
RUN sed -i "s|http://deb.debian.org|${APT_MIRROR}|g" /etc/apt/sources.list.d/debian.sources \
    && apt-get -o Acquire::ForceIPv4=true -o Acquire::Retries=2 -o Acquire::http::Timeout=180 -o Acquire::https::Timeout=30 update \
    && apt-get -o Acquire::ForceIPv4=true -o Acquire::Retries=2 -o Acquire::http::Timeout=180 -o Acquire::https::Timeout=30 install -y --no-install-recommends \
    bash ca-certificates curl git procps ripgrep tmux unzip \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /opt/task/requirements.txt
RUN python -m pip install --no-cache-dir -r /opt/task/requirements.txt
WORKDIR /app
COPY assets/ /app/
COPY inputs/ /app/
RUN mkdir -p /app/submission /app/work/environment \
    && python /app/check_environment.py > /app/work/environment/build-check.json \
    && python -m pip freeze > /app/work/environment/installed-packages.txt
CMD ["sleep", "infinity"]
