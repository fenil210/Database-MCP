# DB-MCP Installation Guide for PyPI Users

## Quick Installation

```bash
pip install db-mcp
```

## Step-by-Step Setup

### 1. Install DB-MCP

```bash
pip install db-mcp
```

### 2. Install Database Driver(s)

Depending on which database(s) you'll connect to:

```bash
# PostgreSQL
pip install psycopg2-binary

# MySQL
pip install mysql-connector-python

# SQL Server (Windows only)
pip install pyodbc

# Or install all drivers at once
pip install db-mcp[all]
```

### 3. Generate Configuration File

```bash
db-mcp --init
```

This creates `config.json` with examples for all database types.

### 4. Edit Configuration

Open `config.json` and update with your database details:

```json
{
  "databases": {
    "my_database": {
      "type": "mysql",
      "host": "localhost",
      "port": 3306,
      "database": "your_database_name",
      "username": "your_username",
      "password": "your_password",
      "read_only": true
    }
  }
}
```

**Remove any database entries you don't need!**

### 5. Test the Connection

```bash
db-mcp --config config.json
```

If successful, you should see:

```
==================================================
DB-MCP Server Starting...
==================================================
Loaded 1 database(s): my_database
Connected to database 'my_database' (mysql)
Server ready and listening for connections
==================================================
```

Press `Ctrl+C` to stop.

### 6. Configure Your AI Agent

#### For Claude Desktop

**Windows:**

1. Open: `%APPDATA%\Claude\claude_desktop_config.json`
2. Add:

```json
{
  "mcpServers": {
    "database": {
      "command": "db-mcp",
      "args": ["--config", "C:\\path\\to\\your\\config.json"]
    }
  }
}
```

**Mac:**

1. Open: `~/Library/Application Support/Claude/claude_desktop_config.json`
2. Add:

```json
{
  "mcpServers": {
    "database": {
      "command": "db-mcp",
      "args": ["--config", "/path/to/your/config.json"]
    }
  }
}
```

**Linux:**

1. Open: `~/.config/Claude/claude_desktop_config.json`
2. Add:

```json
{
  "mcpServers": {
    "database": {
      "command": "db-mcp",
      "args": ["--config", "/path/to/your/config.json"]
    }
  }
}
```

### 7. Restart Claude Desktop

Completely quit and restart Claude Desktop to load the MCP server.

## Configuration Examples

### PostgreSQL

```json
{
  "databases": {
    "my_postgres": {
      "type": "postgresql",
      "host": "localhost",
      "port": 5432,
      "database": "mydb",
      "username": "postgres",
      "password": "password",
      "read_only": true
    }
  }
}
```

### MySQL

```json
{
  "databases": {
    "my_mysql": {
      "type": "mysql",
      "host": "localhost",
      "port": 3306,
      "database": "mydb",
      "username": "root",
      "password": "password",
      "read_only": true
    }
  }
}
```

### SQLite

```json
{
  "databases": {
    "my_sqlite": {
      "type": "sqlite",
      "path": "./my_database.db",
      "read_only": false
    }
  }
}
```

### MS-SQL

```json
{
  "databases": {
    "my_mssql": {
      "type": "mssql",
      "host": "localhost",
      "port": 1433,
      "database": "mydb",
      "username": "root",
      "password": "password",
      "driver": "ODBC Driver 18 for SQL Server",
      "read_only": true
    }
  }
}
```

### Multiple Databases

```json
{
  "databases": {
    "production": {
      "type": "postgresql",
      "host": "prod.example.com",
      "database": "prod_db",
      "username": "readonly",
      "password": "$PROD_PASSWORD",
      "read_only": true
    },
    "local": {
      "type": "sqlite",
      "path": "./local.db",
      "read_only": false
    }
  }
}
```

## Using Environment Variables (Recommended)

Instead of hardcoding passwords, use environment variables:

1. In `config.json`:

```json
{
  "databases": {
    "my_database": {
      "type": "mysql",
      "host": "localhost",
      "database": "mydb",
      "username": "$DB_USER",
      "password": "$DB_PASSWORD",
      "read_only": true
    }
  }
}
```

2. Create `.env` file:

```
DB_USER=your_username
DB_PASSWORD=your_password
```

3. Or set system environment variables

## Troubleshooting

### Command not found: db-mcp

**Solution 1:** Check if Python Scripts directory is in PATH

```bash
# Windows
where db-mcp

# Mac/Linux
which db-mcp
```

**Solution 2:** Use Python module directly

```bash
python -m db_mcp.server --config config.json
```

**Solution 3:** Reinstall

```bash
pip uninstall db-mcp
pip install db-mcp
```

### Database connection errors

1. Verify database is running
2. Check credentials in config.json
3. Test with database client first
4. Make sure you installed the correct driver

### Windows: ODBC Driver not found (SQL Server)

Download and install: [ODBC Driver 17 for SQL Server](https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)

### Config file not found

Make sure to use **absolute paths** in Claude Desktop config:

**Wrong:**

```json
"args": ["--config", "config.json"]
```

**Correct:**

```json
"args": ["--config", "/full/path/to/config.json"]
```

## Updating DB-MCP

```bash
pip install --upgrade db-mcp
```

## Uninstalling

```bash
pip uninstall db-mcp
```

## Getting Help

* GitHub Issues: https://github.com/fenil210/Database-MCP/issues
* Documentation: See main README.md

## Next Steps

Once installed and configured, you can:

1. Ask Claude: "What tables are in my database?"
2. Ask Claude: "Show me the schema for the users table"
3. Ask Claude: "How many records are in the orders table?"
4. And much more!

The AI agent will automatically use the appropriate database tools.
