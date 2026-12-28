from database import get_connection

def create_chat(title):
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO chats(title) VALUES(?)",
        (title,)
    )
    conn.commit()
    chat_id = cursor.lastrowid
    conn.close()
    return chat_id

def get_all_chats():
    conn = get_connection()
    chats = conn.execute(
        "SELECT * FROM chats ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [dict(chat) for chat in chats]  # ✅ Convert to dict

def save_message(chat_id, role, content):
    conn = get_connection()
    conn.execute(
        "INSERT INTO messages (chat_id, role, content) VALUES (?, ?, ?)",
        (chat_id, role, content)
    )
    conn.commit()
    conn.close()

def get_chat_history(chat_id):
    conn = get_connection()
    messages = conn.execute(
        "SELECT role, content FROM messages WHERE chat_id = ? ORDER BY id",
        (chat_id,)
    ).fetchall()
    conn.close()
    return [dict(msg) for msg in messages]  # ✅ Convert to dict

def rename_chat(chat_id, new_title):
    conn = get_connection()
    conn.execute(
        "UPDATE chats SET title = ? WHERE id = ?",
        (new_title, chat_id)
    )
    conn.commit()
    conn.close()

def delete_chat(chat_id):
    conn = get_connection()
    conn.execute("DELETE FROM messages WHERE chat_id=?", (chat_id,))
    conn.execute("DELETE FROM chats WHERE id=?", (chat_id,))
    conn.commit()
    conn.close()
