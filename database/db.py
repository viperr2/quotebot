import aiosqlite

DB_NAME = "database.db"


async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:

        await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            generated INTEGER DEFAULT 0
        )
        """)

        await db.execute("""
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            quote TEXT
        )
        """)

        await db.commit()


async def add_user(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
        INSERT OR IGNORE INTO users (user_id)
        VALUES (?)
        """, (user_id,))
        await db.commit()


async def increment_quotes(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
        UPDATE users
        SET generated = generated + 1
        WHERE user_id = ?
        """, (user_id,))
        await db.commit()


async def get_profile(user_id):
    async with aiosqlite.connect(DB_NAME) as db:

        cursor = await db.execute("""
        SELECT generated
        FROM users
        WHERE user_id = ?
        """, (user_id,))

        data = await cursor.fetchone()

        cursor = await db.execute("""
        SELECT COUNT(*)
        FROM favorites
        WHERE user_id = ?
        """, (user_id,))

        favorites = await cursor.fetchone()

        return {
            "generated": data[0],
            "favorites": favorites[0]
        }


async def add_favorite(user_id, quote):

    async with aiosqlite.connect(DB_NAME) as db:

        cursor = await db.execute("""
        SELECT * FROM favorites
        WHERE user_id = ? AND quote = ?
        """, (user_id, quote))

        exists = await cursor.fetchone()

        if exists:
            return False

        await db.execute("""
        INSERT INTO favorites (user_id, quote)
        VALUES (?, ?)
        """, (user_id, quote))

        await db.commit()

        return True


async def get_favorites(user_id):

    async with aiosqlite.connect(DB_NAME) as db:

        cursor = await db.execute("""
        SELECT quote
        FROM favorites
        WHERE user_id = ?
        """, (user_id,))

        return await cursor.fetchall()