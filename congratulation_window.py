import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QMessageBox, QTextEdit, QLineEdit
)
from PyQt6.QtCore import Qt, QSize, QPropertyAnimation, QEasingCurve, QPoint
from PyQt6.QtGui import QFont, QColor, QPalette
from styles import CONGRATULATION_STYLE, SUCCESS_BUTTON_STYLE, LARGE_BUTTON_STYLE
from database import db

class CongratulationWindow(QMainWindow):
    def __init__(self, user_info, prize_info):
        super().__init__()
        self.user_info = user_info
        self.prize_info = prize_info
        
        self.setWindowTitle("🎉 恭喜中奖！")
        self.setMinimumSize(800, 600)
        self.setStyleSheet(CONGRATULATION_STYLE)
        
        self.init_ui()
        self.start_animations()
    
    def init_ui(self):
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(30)
        main_layout.setContentsMargins(50, 50, 50, 50)
        
        # 标题区域
        title_label = QLabel("🎊 恭喜您中奖！ 🎊")
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 48px;
                font-weight: bold;
            }
        """)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setFont(QFont("Microsoft YaHei", 48, QFont.Weight.Bold))
        main_layout.addWidget(title_label)
        
        # 添加弹性空间
        main_layout.addStretch()
        
        # 中奖信息卡片
        info_card = QWidget()
        info_card.setStyleSheet("""
            QWidget {
                background-color: rgba(255, 255, 255, 0.95);
                border-radius: 20px;
                padding: 30px;
            }
        """)
        info_layout = QVBoxLayout(info_card)
        info_layout.setSpacing(20)
        
        # 用户信息
        user_name_label = QLabel(f"中奖用户：{self.user_info['name']}")
        user_name_label.setStyleSheet("""
            QLabel {
                color: #303133;
                font-size: 20px;
                font-weight: bold;
            }
        """)
        user_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info_layout.addWidget(user_name_label)
        
        user_id_label = QLabel(f"用户ID：{self.user_info['user_id']}")
        user_id_label.setStyleSheet("""
            QLabel {
                color: #606266;
                font-size: 16px;
            }
        """)
        user_id_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info_layout.addWidget(user_id_label)
        
        # 分隔线
        separator1 = QLabel()
        separator1.setStyleSheet("background-color: #e4e7ed; max-height: 2px; margin: 10px 50px;")
        info_layout.addWidget(separator1)
        
        # 奖品信息
        prize_level_label = QLabel(f"🎁 {self.prize_info['level']}")
        prize_level_label.setStyleSheet("""
            QLabel {
                color: #E6A23C;
                font-size: 28px;
                font-weight: bold;
            }
        """)
        prize_level_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info_layout.addWidget(prize_level_label)
        
        prize_name_label = QLabel(self.prize_info['name'])
        prize_name_label.setStyleSheet("""
            QLabel {
                color: #409EFF;
                font-size: 36px;
                font-weight: bold;
            }
        """)
        prize_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info_layout.addWidget(prize_name_label)
        
        if self.prize_info.get('description'):
            prize_desc_label = QLabel(f"奖品描述：{self.prize_info['description']}")
            prize_desc_label.setStyleSheet("""
                QLabel {
                    color: #909399;
                    font-size: 14px;
                }
            """)
            prize_desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            prize_desc_label.setWordWrap(True)
            info_layout.addWidget(prize_desc_label)
        
        main_layout.addWidget(info_card)
        
        # 添加弹性空间
        main_layout.addStretch()
        
        # 操作按钮区域
        button_layout = QHBoxLayout()
        button_layout.setSpacing(30)
        
        # 联系管理员按钮
        contact_button = QPushButton("📞 联系管理员")
        contact_button.setMinimumSize(250, 70)
        contact_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f093fb, stop:1 #f5576c);
                color: white;
                border: none;
                border-radius: 15px;
                padding: 15px 30px;
                font-size: 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f4a8ff, stop:1 #f76b7a);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #d87de6, stop:1 #e04b5a);
            }
        """)
        contact_button.clicked.connect(self.show_contact_dialog)
        button_layout.addWidget(contact_button)
        
        # 关闭按钮
        close_button = QPushButton("关闭")
        close_button.setMinimumSize(150, 70)
        close_button.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 0.3);
                color: white;
                border: 2px solid white;
                border-radius: 15px;
                padding: 15px 30px;
                font-size: 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.5);
            }
            QPushButton:pressed {
                background-color: rgba(255, 255, 255, 0.2);
            }
        """)
        close_button.clicked.connect(self.close)
        button_layout.addWidget(close_button)
        
        main_layout.addLayout(button_layout)
    
    def start_animations(self):
        # 创建标题动画
        title_animation = QPropertyAnimation(self.findChild(QLabel, "title_label"), b"pos")
        # 这里可以添加更复杂的动画效果
        
    def show_contact_dialog(self):
        # 显示联系管理员对话框
        dialog = ContactAdminDialog(self.user_info, self.prize_info, self)
        dialog.exec()

class ContactAdminDialog(QMessageBox):
    def __init__(self, user_info, prize_info, parent=None):
        super().__init__(parent)
        self.user_info = user_info
        self.prize_info = prize_info
        
        self.setWindowTitle("联系管理员")
        self.setIcon(QMessageBox.Icon.Information)
        
        # 获取管理员信息
        admin = db.get_admin_by_id(1)  # 默认管理员
        
        message = f"🎊 恭喜您中奖！\n\n"
        message += f"中奖用户：{user_info['name']}\n"
        message += f"用户ID：{user_info['user_id']}\n"
        message += f"中奖奖项：{prize_info['level']}\n"
        message += f"奖品名称：{prize_info['name']}\n\n"
        
        if admin:
            message += f"📞 请联系管理员领取奖品：\n"
            message += f"管理员：{admin['name']}\n"
            if admin.get('phone'):
                message += f"联系电话：{admin['phone']}\n"
        else:
            message += "请联系活动主办方领取奖品。"
        
        self.setText(message)
        self.setStandardButtons(QMessageBox.StandardButton.Ok)
        self.setButtonText(QMessageBox.StandardButton.Ok, "我知道了")
        
        # 设置样式
        self.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QMessageBox QLabel {
                color: #303133;
                font-size: 14px;
                font-family: "Microsoft YaHei";
            }
            QMessageBox QPushButton {
                background-color: #409EFF;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
                min-width: 100px;
            }
            QMessageBox QPushButton:hover {
                background-color: #66b1ff;
            }
            QMessageBox QPushButton:pressed {
                background-color: #3a8ee6;
            }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # 测试数据
    test_user = {"id": 1, "user_id": "U001", "name": "测试用户", "phone": "13800138000"}
    test_prize = {"id": 1, "name": "iPhone 15", "level": "一等奖", "quantity": 1, "description": "最新款苹果手机"}
    
    window = CongratulationWindow(test_user, test_prize)
    window.show()
    sys.exit(app.exec())
