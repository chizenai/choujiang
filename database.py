import sqlite3
import os
from datetime import datetime, date
from typing import List, Dict, Optional, Any
import random

class DatabaseManager:
    def __init__(self, db_path: str = "lottery.db"):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # 创建用户表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                phone TEXT,
                department TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 创建活动表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                start_time TIMESTAMP NOT NULL,
                end_time TIMESTAMP NOT NULL,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 创建奖品表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS prizes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                level TEXT NOT NULL,
                quantity INTEGER NOT NULL DEFAULT 1,
                won_quantity INTEGER NOT NULL DEFAULT 0,
                description TEXT,
                FOREIGN KEY (event_id) REFERENCES events (id)
            )
        ''')
        
        # 创建抽奖记录表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS lottery_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                prize_id INTEGER,
                draw_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_winner BOOLEAN DEFAULT FALSE,
                FOREIGN KEY (event_id) REFERENCES events (id),
                FOREIGN KEY (user_id) REFERENCES users (id),
                FOREIGN KEY (prize_id) REFERENCES prizes (id)
            )
        ''')
        
        # 创建管理员表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS admins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                name TEXT NOT NULL,
                phone TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 插入默认管理员
        cursor.execute('''
            INSERT OR IGNORE INTO admins (username, password, name, phone)
            VALUES ('admin', 'admin123', '系统管理员', '13800138000')
        ''')
        
        conn.commit()
        conn.close()
    
    # 用户相关操作
    def add_user(self, user_id: str, name: str, phone: str = "", department: str = "") -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (user_id, name, phone, department)
                VALUES (?, ?, ?, ?)
            ''', (user_id, name, phone, department))
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def get_user_by_user_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_user_by_id(self, id: int) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_all_users(self) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # 活动相关操作
    def add_event(self, name: str, description: str, start_time: str, end_time: str) -> int:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO events (name, description, start_time, end_time, status)
            VALUES (?, ?, ?, ?, 'pending')
        ''', (name, description, start_time, end_time))
        event_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return event_id
    
    def get_event_by_id(self, event_id: int) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM events WHERE id = ?', (event_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_all_events(self) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM events ORDER BY created_at DESC')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_active_events(self) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('''
            SELECT * FROM events 
            WHERE status = 'active' 
            AND start_time <= ? 
            AND end_time >= ?
            ORDER BY start_time
        ''', (now, now))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def update_event_status(self, event_id: int, status: str) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE events SET status = ? WHERE id = ?
        ''', (status, event_id))
        conn.commit()
        affected = cursor.rowcount > 0
        conn.close()
        return affected
    
    # 奖品相关操作
    def add_prize(self, event_id: int, name: str, level: str, quantity: int, description: str = "") -> int:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO prizes (event_id, name, level, quantity, won_quantity, description)
            VALUES (?, ?, ?, ?, 0, ?)
        ''', (event_id, name, level, quantity, description))
        prize_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return prize_id
    
    def get_prizes_by_event(self, event_id: int) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM prizes WHERE event_id = ? ORDER BY level', (event_id,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_prize_by_id(self, prize_id: int) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM prizes WHERE id = ?', (prize_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def update_prize_won_quantity(self, prize_id: int, increment: int = 1) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE prizes SET won_quantity = won_quantity + ? WHERE id = ?
        ''', (increment, prize_id))
        conn.commit()
        affected = cursor.rowcount > 0
        conn.close()
        return affected
    
    # 抽奖相关操作
    def draw_lottery(self, event_id: int, user_id: int) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # 检查用户是否已经参与过该活动
        cursor.execute('''
            SELECT * FROM lottery_records WHERE event_id = ? AND user_id = ?
        ''', (event_id, user_id))
        if cursor.fetchone():
            conn.close()
            return None
        
        # 获取活动的所有奖品
        prizes = self.get_prizes_by_event(event_id)
        
        # 筛选还有剩余的奖品
        available_prizes = [p for p in prizes if p['won_quantity'] < p['quantity']]
        
        if not available_prizes:
            # 没有奖品了，记录未中奖
            cursor.execute('''
                INSERT INTO lottery_records (event_id, user_id, is_winner)
                VALUES (?, ?, 0)
            ''', (event_id, user_id))
            conn.commit()
            conn.close()
            return {"is_winner": False, "prize": None}
        
        # 公平概率算法：每个用户中奖概率相同，基于奖品数量
        # 计算总中奖概率 = 剩余奖品数量 / 潜在参与人数（简化为公平随机）
        # 这里使用简单的随机算法，确保每个用户中奖机会均等
        
        # 按奖项级别排序，高等级奖项先抽
        available_prizes.sort(key=lambda x: x['level'])
        
        # 为每个可用奖品分配权重，确保公平
        # 简单实现：随机选择一个奖品，然后随机决定是否中奖
        # 更公平的实现：基于奖品数量的概率分布
        
        # 计算总概率
        total_prizes = sum(p['quantity'] - p['won_quantity'] for p in available_prizes)
        
        # 假设潜在参与人数为当前用户数（简化）
        users = self.get_all_users()
        total_users = len(users) if users else 1
        
        # 中奖概率 = 剩余奖品数 / 总用户数
        win_probability = min(total_prizes / total_users, 1.0)
        
        if random.random() <= win_probability:
            # 中奖了，选择一个奖品
            # 按奖品剩余数量加权选择
            prize_weights = [p['quantity'] - p['won_quantity'] for p in available_prizes]
            selected_prize = random.choices(available_prizes, weights=prize_weights, k=1)[0]
            
            # 更新奖品已中数量
            self.update_prize_won_quantity(selected_prize['id'])
            
            # 记录中奖
            cursor.execute('''
                INSERT INTO lottery_records (event_id, user_id, prize_id, is_winner)
                VALUES (?, ?, ?, 1)
            ''', (event_id, user_id, selected_prize['id']))
            conn.commit()
            conn.close()
            
            return {"is_winner": True, "prize": selected_prize}
        else:
            # 未中奖
            cursor.execute('''
                INSERT INTO lottery_records (event_id, user_id, is_winner)
                VALUES (?, ?, 0)
            ''', (event_id, user_id))
            conn.commit()
            conn.close()
            
            return {"is_winner": False, "prize": None}
    
    def get_lottery_records(self, event_id: int = None) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if event_id:
            cursor.execute('''
                SELECT lr.*, u.name as user_name, u.user_id, p.name as prize_name, p.level
                FROM lottery_records lr
                LEFT JOIN users u ON lr.user_id = u.id
                LEFT JOIN prizes p ON lr.prize_id = p.id
                WHERE lr.event_id = ?
                ORDER BY lr.draw_time DESC
            ''', (event_id,))
        else:
            cursor.execute('''
                SELECT lr.*, u.name as user_name, u.user_id, p.name as prize_name, p.level
                FROM lottery_records lr
                LEFT JOIN users u ON lr.user_id = u.id
                LEFT JOIN prizes p ON lr.prize_id = p.id
                ORDER BY lr.draw_time DESC
            ''')
        
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_user_lottery_records(self, user_id: int) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT lr.*, e.name as event_name, p.name as prize_name, p.level
            FROM lottery_records lr
            LEFT JOIN events e ON lr.event_id = e.id
            LEFT JOIN prizes p ON lr.prize_id = p.id
            WHERE lr.user_id = ?
            ORDER BY lr.draw_time DESC
        ''', (user_id,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # 管理员相关操作
    def verify_admin(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM admins WHERE username = ? AND password = ?
        ''', (username, password))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_admin_by_id(self, admin_id: int) -> Optional[Dict[str, Any]]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM admins WHERE id = ?', (admin_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

# 初始化数据库管理器
db = DatabaseManager()
