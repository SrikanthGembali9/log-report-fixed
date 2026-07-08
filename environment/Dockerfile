FROM python:3.12-slim

WORKDIR /app

COPY access.log /app/access.log

RUN pip install --no-cache-dir \
    pytest \
    pytest-json-ctrf

CMD ["/bin/bash"]