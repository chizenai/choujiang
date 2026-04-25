import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QMessageBox, QStackedWidget
)
from PyQt6.QtCore import Qt, QTimer, QSize
from PyQt6.QtGui import QFont, QIcon
from styles import MAIN_WINDOW_STYLE, TITLE_LABEL_STYLE, SUBTITLE_LABEL_STYLE
from user_window import UserWindow
from admin_login import AdminLoginWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("活动抽奖系统")
        self.setMinimumSize(900, 600)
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
        title_label = QLabel("🎊 活动抽奖系统 🎊")
        title_label.setStyleSheet(TITLE_LABEL_STYLE)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setFont(QFont("Microsoft YaHei", 32, QFont.Weight.Bold))
        main_layout.addWidget(title_label)
        
        # 副标题
        subtitle_label = QLabel("公平、透明、高效的抽奖解决方案")
        subtitle_label.setStyleSheet(SUBTITLE_LABEL_STYLE)
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setFont(QFont("Microsoft YaHei", 16))
        main_layout.addWidget(subtitle_label)
        
        # 添加弹性空间
        main_layout.addStretch()
        
        # 按钮区域
        button_layout = QHBoxLayout()
        button_layout.setSpacing(40)
        
        # 用户端按钮
        user_button = QPushButton("用户端")
        user_button.setMinimumSize(250, 120)
        user_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #4facfe, stop:1 #00f2fe);
                color: white;
                border: none;
                border-radius: 15px;
                padding: 20px;
                font-size: 24px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #6bb9ff, stop:1 #33f5fe);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #3d9be6, stop:1 #00d4e0);
            }
        """)
        user_button.clicked.connect(self.open_user_window)
        button_layout.addWidget(user_button)
        
        # 管理员端按钮
        admin_button = QPushButton("管理员端")
        admin_button.setMinimumSize(250, 120)
        admin_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f093fb, stop:1 #f5576c);
                color: white;
                border: none;
                border-radius: 15px;
                padding: 20px;
                font-size: 24px;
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
        admin_button.clicked.connect(self.open_admin_login)
        button_layout.addWidget(admin_button)
        
        main_layout.addLayout(button_layout)
        
        # 添加弹性空间
        main_layout.addStretch()
        
        # 底部信息
        footer_label = QLabel("© 2024 活动抽奖系统 | 公平抽奖，快乐参与")
        footer_label.setStyleSheet("color: #909399; font-size: 12px;")
        footer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(footer_label)
    
    def open_user_window(self):
        self.user_window = UserWindow()
        self.user_window.go_back_signal.connect(self.show)
        self.user_window.show()
        self.hide()
    
    def open_admin_login(self):
        self.admin_login = AdminLoginWindow()
        self.admin_login.login_success.connect(self.on_admin_login_success)
        self.admin_login.go_back_signal.connect(self.show)
        self.admin_login.show()
    
    def on_admin_login_success(self, admin_info):
        from admin_window import AdminWindow
        self.admin_window = AdminWindow(admin_info)
        self.admin_window.go_back_signal.connect(self.show)
        self.admin_window.show()
        self.hide()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # 设置应用样式
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())
