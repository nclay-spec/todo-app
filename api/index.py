import os
from todo import flask_app as app


# In Vercel, the entrypoint needs to expose a module-level variable named `app` for Python serverless.
# Ensure a serverless-friendly storage path
os.environ.setdefault("TASKS_PATH", "/tmp/tasks.json")


