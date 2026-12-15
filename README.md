🌐 **English** · [فارسی](README.fa.md)

# V2RayProxyMaster

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-1.42+-26A5E4?logo=telegram&logoColor=white)](https://docs.telethon.dev/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D?logo=redis&logoColor=white)](https://redis.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An asynchronous Telegram bot built with **Telethon**, **SQLAlchemy**, **Alembic**, **Redis**, and **ARQ** for distributing operator-specific **V2Ray**, **Telegram Proxy**, and **Napsternet** configurations with community connection ratings, forced channel membership verification, referral rewards, and a full admin management panel.

---

## Features

- **Operator-Based Config Delivery**: Users choose their Iranian ISP / mobile operator (**Hamrah-e Avval**, **Irancell**, **Samantel**, **Rightel**, **Shatel**, or **Mokhaberat**) and request random configurations across three service types:
  - **V2Ray Configs**
  - **Telegram Proxies**
  - **Napsternet Configs**
  - Includes a **Next Service** inline button for quick cycling through available configs.
- **Community Connection Ratings**: Users can report whether a configuration connected (`Yes, Connected` / `No, Not Connected`). Once a config gathers more than 10 votes, its connection success percentage is displayed alongside the config.
- **Forced Channel Membership**:
  - Middleware verifies required channel subscriptions before granting access.
  - Real-time `ChatAction` listener detects channel joins/leaves and notifies users if they leave a required channel.
  - Hourly ARQ background cron job (`membership_checker`) re-checks user memberships.
- **Referral & Bonus System**: Generates unique referral codes per user (`shortuuid`) and awards configurable start and referral bonuses.
- **Admin Dashboard (`/admin`)**:
  - **Bot Statistics**: Total users, new users (today / last 7 days / last 30 days), admin count, banned users, and required channels.
  - **VPN Management**: Add configs per operator and service type (stored in `VPN_CHANNEL`), inspect configs by ID, and delete configs.
  - **User Management**: Search users by Telegram ID, ban/unban users, and adjust individual or global user balances.
  - **Admin Management**: View, promote, and remove administrators (with owner protection).
  - **Channel Management**: Add (via forwarded channel message) and remove required subscription channels.
  - **Broadcast Panel**: Send or forward messages to a single user or broadcast to all users asynchronously via ARQ workers.
  - **Bot Settings**: Dynamically update start and referral bonus amounts.
- **Internationalization (i18n)**: Powered by Babel / GNU Gettext with Persian (`fa`) translations compiled in `locales/fa/LC_MESSAGES/`.

---

## Tech Stack

- **Runtime & Package Manager**: Python `>=3.10` (Docker image uses Python `3.13-slim`), [`uv`](https://docs.astral.sh/uv/)
- **Telegram Framework**: `telethon`
- **Database & Migrations**: PostgreSQL (`asyncpg`, `sqlalchemy` async ORM, `alembic`) — `beanie` (MongoDB) is also included in dependencies
- **Cache, FSM & Background Queue**: `redis`, `arq` (async worker queue + cron jobs)
- **Validation & Serialization**: `pydantic`, `pydantic-settings`, `orjson`
- **Localization & Utilities**: `babel`, `shortuuid`, `nest-asyncio`, `ruff`
- **Containerization**: Docker & Docker Compose

---

## Project Structure

```text
v2ray-proxy-master/
├── alembic/                    # Alembic migration environment & versions
├── app/
│   ├── bot/
│   │   ├── handlers/           # Admin, client, channel, middleware, and navigation handlers
│   │   ├── keyboards/          # Reply and inline keyboard builders & commands
│   │   ├── utils/              # Event filters and bot utilities
│   │   └── entrypoint.py       # Bot startup & default DB initialization
│   ├── constants/              # Shared button texts and message templates
│   ├── core/                   # Settings (pydantic-settings), FSM states, i18n context
│   ├── infrastructure/         # DB engines (SQL/Mongo), Redis cache, logging, Telethon client
│   ├── repositories/           # DB and Redis FSM repositories
│   ├── schemas/                # Pydantic domain schemas
│   ├── services/               # Business logic layer (users, VPNs, ratings, channels, settings)
│   └── workers/                # ARQ worker entrypoint, queue factory, and background tasks
├── locales/                    # Babel POT template and compiled Persian (.po/.mo) locales
├── scripts/
│   ├── alembic/                # CLI wrappers for alembic revision & upgrade
│   └── i18n/                   # CLI wrappers for pybabel extract, update, compile, new locale
├── tests/                      # Test suite directory
├── .env.example                # Example environment variables
├── Dockerfile                  # Multi-stage uv-based production image
├── docker-compose.yml          # PostgreSQL, Redis, migrate, bot, and worker services
└── pyproject.toml              # Project metadata, dependencies, and script entrypoints
```

---

## Getting Started

### Prerequisites

- **Docker & Docker Compose** (recommended), or:
- **Python 3.10+** (3.13 recommended), **`uv`**, **PostgreSQL**, and **Redis**
- Telegram `API_ID`, `API_HASH` (from [my.telegram.org](https://my.telegram.org)) and `BOT_TOKEN` (from [@BotFather](https://t.me/BotFather))
- A private/storage Telegram channel (`VPN_CHANNEL`) where the bot is added as an administrator to store and fetch VPN configs

### 1. Clone the Repository

```bash
git clone https://github.com/Arbabpouri/v2ray-proxy-master.git
cd v2ray-proxy-master
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

> **Note:** Make sure to also set `BOT_SESSION_NAME` (required by `app/core/settings.py`) and, if using `docker-compose.yml`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, and `REDIS_PASSWORD`. Also ensure `SESSION_PATH` points to a directory (e.g., `sessions/`).

### 3. Run with Docker Compose

```bash
docker compose up --build -d
```

This starts:
- `postgres` (PostgreSQL 16)
- `redis` (Redis 7)
- `migrate` (runs `alembic_upgrade` automatically)
- `bot` (runs the Telethon bot)
- `worker` (runs the ARQ background worker & hourly membership check cron)

### 4. Run Locally with `uv`

```bash
# Install dependencies
uv sync

# Compile translation files
uv run i18n_compile

# Run database migrations
uv run alembic_upgrade

# Start the Telegram bot
uv run bot

# In a separate terminal, start the ARQ worker
uv run worker
```

---

## Configuration

All settings are loaded via `pydantic-settings` from `.env` (defined in `app/core/settings.py`):

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `SESSION_PATH` | Yes | — | Directory path where Telethon session files are stored |
| `BOT_SESSION_NAME` | Yes | — | Session file name for the bot client |
| `WORKER_SESSION_NAME` | No | `worker` | Session file name for the ARQ worker Telethon client |
| `API_ID` | Yes | — | Telegram API ID |
| `API_HASH` | Yes | — | Telegram API Hash |
| `BOT_TOKEN` | Yes | — | Telegram Bot Token |
| `POSTGRES_DSN` | Conditional* | `None` | Async PostgreSQL DSN (`postgresql+asyncpg://...`) |
| `MONGO_DSN` | Conditional* | `None` | MongoDB DSN (if using MongoDB instead of PostgreSQL) |
| `REDIS_DSN` | Yes | — | Redis DSN for FSM states and caching |
| `REDIS_WORKER_DSN` | Yes | — | Redis DSN for ARQ job queue |
| `OWNER_USER_ID` | Yes | — | Telegram user ID of the bot owner |
| `ADMINS` | No | `[]` | JSON list or comma-separated admin Telegram user IDs |
| `SUPPORT_CHAT` | No | `None` | Telegram chat/channel ID for logging/support |
| `VPN_CHANNEL` | Yes | — | Telegram channel ID where VPN config messages are stored (bot must be admin) |
| `I18N_PATH` | No | `locales` | Path to compiled Babel locale files |
| `DEFAULT_LANG` | No | `fa` | Default language code |
| `LANGUAGES` | No | `["fa"]` | Enabled language codes (e.g., `["fa", "en"]`) |
| `DEFAULT_REFERRAL_BONUS` | No | `5` | Initial referral bonus saved to DB on first run |
| `DEFAULT_START_BONUS` | No | `10` | Initial start bonus saved to DB on first run |
| `ENVIRONMENT` | No | `development` | Application environment |
| `LOG_LEVEL` | No | `DEBUG` | Logging verbosity level |

\* At least one of `POSTGRES_DSN` or `MONGO_DSN` must be provided.

For `docker-compose.yml`, also define `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, and `REDIS_PASSWORD` in `.env`.

---

## Usage

### Bot Commands

- `/start` — Register/open the user dashboard, check required channel memberships, select an operator, and request V2Ray, Telegram Proxy, or Napsternet configs.
- `/admin` — Open the admin management panel (accessible to users listed in `ADMINS` or promoted via Admin Management).

### CLI Scripts (`pyproject.toml`)

```bash
uv run bot               # Start the Telegram bot
uv run worker            # Start the ARQ background worker
uv run alembic_upgrade   # Apply Alembic migrations (default: head)
uv run alembic_revision  # Generate a new Alembic migration
uv run i18n_extract      # Extract translatable strings into locales/messages.pot
uv run i18n_update       # Update .po files from locales/messages.pot
uv run i18n_compile      # Compile .po files to .mo binaries
uv run i18n_new_locale   # Initialize a new locale directory
```

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
