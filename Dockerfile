FROM python:3.10-slim

WORKDIR /app

ENV APP_NAME="DevOps Dashboard" \
    APP_VERSION="1.0" \
    AUTHOR="Nilesh" \
    PORT=5000

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

ADD https://raw.githubusercontent.com/nileshnick2842/python_code_with_dockerinstructions_all/master/banner.txt /app/banner.txt

COPY devops_code.py .

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
    CMD curl -f http://localhost:5000/health || exit 1

ENTRYPOINT ["python"]
CMD ["devops_code.py"]