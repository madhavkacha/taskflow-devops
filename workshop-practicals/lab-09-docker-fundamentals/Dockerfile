# Practical 09 - Docker fundamentals: containerise the TaskFlow app and publish it to Docker Hub (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-09-tasks
# Starter folder: workshop-practicals/lab-09-docker-fundamentals/

# T2: the base image from the requirements
FROM <CHANGES NEEDED>

ENV APP_ENV=lab \
    APP_VERSION=1.0 \
    PORT=8000 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# T2: the working directory inside the image
WORKDIR <CHANGES NEEDED>

# T2: create the non-root group and user (BusyBox addgroup/adduser)
RUN <CHANGES NEEDED>

# T2: copy the application in, owned by the non-root user
COPY --chown=<CHANGES NEEDED> app/app.py /app/app.py

# T2: switch the process to the non-root user
USER <CHANGES NEEDED>

# T2: the port the application listens on
EXPOSE <CHANGES NEEDED>

# T2: health check that requests /healthz on port 8000 and fails on error
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD <CHANGES NEEDED>

# T2: start the application
CMD <CHANGES NEEDED>
