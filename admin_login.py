import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QMessageBox, QGroupBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from styles import MAIN_WINDOW_STYLE, TITLE_LABEL_STYLE, LARGE_BUTTON_STYLE
from database import db

class AdminLoginWindow(QMainWindow):
    login_success = pyqtSignal(dict)
    go_back_signal = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("活动抽奖系统 - 管理员登录")
        self.setMinimumSize(800, 600)
        self.setStyleSheet(MAIN_WINDOW_STYLE)
        
        self.init_ui()
    
    def init_ui(self):
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(30)
        main_layout.setContentsMargins(50, 50, 50, 50)
        
        # 标题区域
        title_layout = QHBoxLayout()
        
        title_label = QLabel("🔐 管理员登录")
        title_label.setStyleSheet(TITLE_LABEL_STYLE)
        title_label.setFont(QFont("Microsoft YaHei", 28, QFont.Weight.Bold))
        title_layout.addWidget(title_label)
        
        title_layout.addStretch()
        
        # 返回按钮
        back_button = QPushButton("返回主界面")
        back_button.setStyleSheet("""
            QPushButton {
                background-color: #909399;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #a6a9ad;
            }
            QPushButton:pressed {
                background-color: #82848a;
            }
        """)
        back_button.clicked.connect(self.go_back)
        title_layout.addWidget(back_button)
        
        main_layout.addLayout(title_layout)
        
        # 添加弹性空间
        main_layout.addStretch()
        
        # 登录卡片
        login_card = QGroupBox("管理员登录")
        login_card.setStyleSheet("""
            QGroupBox {
                border: 2px solid #e4e7ed;
                border-radius: 15px;
                margin-top: 20px;
                padding-top: 15px;
                font-weight: bold;
                font-size: 18px;
                color: #303133;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 20px;
                padding: 0 10px;
            }
        """)
        
        login_layout = QVBoxLayout(login_card)
        login_layout.setSpacing(25)
        login_layout.setContentsMargins(50, 50, 50, 50)
        
        # 用户名输入
        username_layout = QVBoxLayout()
        username_layout.setSpacing(10)
        
        username_label = QLabel("用户名:")
        username_label.setFont(QFont("Microsoft YaHei", 16))
        username_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("请输入用户名")
        self.username_input.setMinimumHeight(50)
        self.username_input.setFont(QFont("Microsoft YaHei", 16))
        self.username_input.setText("admin")  # 默认填充
        username_layout.addWidget(self.username_input)
        
        login_layout.addLayout(username_layout)
        
        # 密码输入
        password_layout = QVBoxLayout()
        password_layout.setSpacing(10)
        
        password_label = QLabel("密码:")
        password_label.setFont(QFont("Microsoft YaHei", 16))
        password_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("请输入密码")
        self.password_input.setMinimumHeight(50)
        self.password_input.setFont(QFont("Microsoft YaHei", 16))
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setText("admin123")  # 默认填充
        password_layout.addWidget(self.password_input)
        
        login_layout.addLayout(password_layout)
        
        # 登录按钮
        login_button = QPushButton("登 录")
        login_button.setMinimumHeight(60)
        login_button.setStyleSheet(LARGE_BUTTON_STYLE)
        login_button.setFont(QFont("Microsoft YaHei", 18, QFont.Weight.Bold))
        login_button.clicked.connect(self.login)
        login_layout.addWidget(login_button)
        
        # 提示信息
        hint_label = QLabel("提示：默认账号 admin / admin123")
        hint_label.setStyleSheet("color: #909399; font-size: 14px;")
        hint_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        login_layout.addWidget(hint_label)
        
        main_layout.addWidget(login_card)
        
        # 添加弹性空间
        main_layout.addStretch()
    
    def login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            QMessageBox.warning(self, "提示", "请输入用户名和密码！")
            return
        
        # 验证管理员
        admin = db.verify_admin(username, password)
        
        if admin:
            self.login_success.emit(admin)
            self.close()
        else:
            QMessageBox.critical(self, "错误", "用户名或密码错误！")
    
    def go_back(self):
        self.close()
        self.go_back_signal.emit()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdminLoginWindow()
    window.show()
    sys.exit(app.exec())
