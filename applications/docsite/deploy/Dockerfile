FROM python:3.12-slim

WORKDIR /app
COPY build/site /app/site

# sitemap.xml and robots.txt, from the pages the image carries.
COPY applications/docsite/deploy/sitemap.py /tmp/sitemap.py
RUN python3 /tmp/sitemap.py /app/site https://robohub.ro && rm /tmp/sitemap.py

EXPOSE 8080
CMD ["python3", "-m", "http.server", "8080", "--directory", "/app/site"]
