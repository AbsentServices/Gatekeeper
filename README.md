# Gatekeeper Bot

![Banner](images/GK-Github.png)

A modular Discord security bot designed for global blacklist enforcement, local guild whitelisting, and logging using a local SQLite database.

## Features
- **Global Network Blacklist**: Ban or auto-kick blacklisted users across all shared servers upon joining.
- **Guild Whitelisting**: Exclude specific users per server from security filters.
- **Custom Logging**: Route auto-kick notifications to designated log channels.
- **Local SQLite Backend**: Zero external cloud database dependencies.


## Setup
### 1. Set up a virtual environment and install dependencies:

```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install .
```

### 2. Configure your environment variables:
Create a file named `.env` in the project root. Add your Discord bot token:

```
DISCORD_TOKEN=your_actual_bot_token_here
WEBPANEL_API_KEY=your_secret_api_key_here
```

`WEBPANEL_API_KEY` is the password for the web panel. The panel sends it with each request.
The key is only used by the web panel. The bot does not need it.

### 3. Run the bot:

```
python gatekeeper.py
```

## Commands

All commands also work with the `!` prefix (for example `!setlog`).

| Command | Who can use it | What it does |
| --- | --- | --- |
| `/blacklist user` | Everyone | Check if a user is on the global blacklist. |
| `/blacklist add user [reason]` | Admin | Add a user to the global blacklist and kick them from all servers. |
| `/blacklist remove user` | Admin | Remove a user from the global blacklist. |
| `/blacklist list` | Admin | Show all globally blacklisted users. |
| `/whitelist user` | Admin | Check if a user is whitelisted in this server. |
| `/whitelist add user` | Admin | Exempt a user from the global blacklist in this server. |
| `/whitelist remove user` | Admin | Remove a user from the server whitelist. |
| `/setlog channel` | Admin | Set the channel for security logs and kick reports. |
| `/lockdown [channel] [reason]` | Admin | Block `@everyone` from sending messages in a channel. |
| `/unlock [channel]` | Admin | Allow `@everyone` to send messages in a channel again. |
| `/exportblacklist` | Admin | Download the global blacklist as a CSV file. |
| `/status` | Everyone | Show bot uptime, latency, and server count. |

## Web panel

The web panel is a small local web server. It serves `webpannel/index.html` and the `/api/blacklist` endpoints.

The panel reads `WEBPANEL_API_KEY` from `.env` in the project root. If the variable is not set, the API returns error 503.
If the request has no key or the wrong key, the API returns error 401.
The key is not needed to open the page. You need it to load, add, or remove blacklist entries.

### Run the panel:

```
cd webpannel
python server.py
```

Open `http://127.0.0.1:8000` in your browser.
Enter the API key in the **API Key** field in the top bar.
The panel saves the key in your browser and loads the blacklist.
