# Flask OAuth Middleware Server

A simple Flask middleware server that allows users to log in using Google or GitHub OAuth 2.0.
After successful login, the server stores user information in a secure Flask session cookie and allows access to protected routes.

## Features

- Login with Google
- Login with GitHub
- OAuth 2.0 authorization code flow
- Secure cookie-based session
- Protected route using `login_required`
- Current user API
- Logout
- Clean Flask project structure using Blueprints

## Tech Stack

- Python
- Flask
- Authlib
- python-dotenv
- requests

## Project Structure

```txt
flask-oauth-middleware/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── auth/
│   │   ├── routes.py
│   │   └── decorators.py
│   ├── main/
│   │   └── routes.py
│   └── templates/
│       ├── login.html
│       └── dashboard.html
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── TESTING.md
└── run.py
```


### 3. Install dependencies

<pre class="overflow-visible! px-0!" data-start="1236" data-end="1279"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="relative"><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼd ͼr"><div class="cm-scroller"><pre class="cm-content q9tKkq_readonly m-0"><code><span>pip install </span><span class="ͼn">-r</span><span> requirements.txt</span></code></pre></div></div></div></div></div></div></div></div></div></div></div></div></pre>
